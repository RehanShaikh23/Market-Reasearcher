from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone
from openai import AsyncOpenAI
import json
from fastapi.responses import FileResponse, StreamingResponse
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from demo_data import generate_mock_quantitative_model, generate_mock_strategic_report, generate_mock_qa_audit

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# LLM Configuration
NVIDIA_API_KEY = os.environ.get('NVIDIA_API_KEY')
NIM_BASE_URL = os.environ.get('NIM_BASE_URL', 'https://integrate.api.nvidia.com/v1')
USE_DEMO_MODE = os.environ.get('USE_DEMO_MODE', 'auto')  # auto, always, never

# Models
class MarketStructureInput(BaseModel):
    market_name: str
    scope: str
    countries: List[str]
    segmentation: Optional[str] = None
    base_year: int
    currency: str
    calculate_tam_sam_som: bool
    market_definition: Optional[str] = None
    in_scope: Optional[str] = None
    out_of_scope: Optional[str] = None

class QuantitativeModelInput(BaseModel):
    research_id: str
    confirmed_market_size: Optional[float] = None
    scenario: str = "base_case"

class StrategicReportInput(BaseModel):
    research_id: str

class QAuditInput(BaseModel):
    research_id: str

class MarketResearch(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
    # Step 1: Market Structure
    market_structure: Optional[Dict[str, Any]] = None
    
    # Step 2: Quantitative Model
    quantitative_model: Optional[Dict[str, Any]] = None
    
    # Step 3: Strategic Report
    strategic_report: Optional[Dict[str, Any]] = None
    
    # Step 4: QA Audit
    qa_audit: Optional[Dict[str, Any]] = None
    
    status: str = "structure_pending"  # structure_pending, quantitative_pending, strategic_pending, audit_pending, completed

class ResearchListItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    market_name: str
    created_at: datetime
    status: str


# Helper function to call NVIDIA NIM
async def call_nvidia_nim(system_message: str, user_message: str, session_id: str = "default") -> str:
    """Call NVIDIA NIM API for text generation"""
    try:
        client = AsyncOpenAI(
            base_url=NIM_BASE_URL,
            api_key=NVIDIA_API_KEY
        )
        
        response = await client.chat.completions.create(
            model="meta/llama-3.1-70b-instruct",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            top_p=0.9,
            max_tokens=2048
        )
        
        return response.choices[0].message.content
    except Exception as e:
        error_msg = str(e)
        logging.error(f"Error calling NVIDIA NIM: {error_msg}")
        
        # Check for specific error types
        if "401" in error_msg or "authentication" in error_msg.lower():
            raise HTTPException(
                status_code=401,
                detail="NVIDIA API authentication failed. Please check your API key."
            )
        elif "429" in error_msg or "rate limit" in error_msg.lower():
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Please try again later."
            )
        else:
            raise HTTPException(status_code=500, detail=f"AI processing error: {error_msg}")


# Routes
@api_router.get("/")
async def root():
    return {"message": "Market Intelligence System API"}

@api_router.post("/research/structure")
async def create_market_structure(input_data: MarketStructureInput):
    try:
        # Try to generate market structure using Claude
        system_msg = """You are a senior market research analyst. Your job is to create a detailed market structure framework.
        
Provide your response in JSON format with the following structure:
{
  "market_definition": "clear definition",
  "in_scope": ["item1", "item2"],
  "out_of_scope": ["item1", "item2"],
  "segment_hierarchy": {
    "level_1": ["segment1", "segment2"],
    "level_2": {"segment1": ["subseg1", "subseg2"]}
  },
  "geographic_hierarchy": {
    "regions": ["region1", "region2"],
    "countries": {"region1": ["country1", "country2"]}
  }
}"""
        
        user_msg = f"""Create a comprehensive market structure for:

Market: {input_data.market_name}
Scope: {input_data.scope}
Countries: {', '.join(input_data.countries)}
Base Year: {input_data.base_year}
Currency: {input_data.currency}
Segmentation preference: {input_data.segmentation or 'Standard industry segmentation'}

Ensure segments are MECE (Mutually Exclusive, Collectively Exhaustive)."""
        
        try:
            # Check if we should skip API and use demo mode
            if USE_DEMO_MODE == 'always':
                raise HTTPException(status_code=402, detail="Demo mode enabled")
            
            response = await call_nvidia_nim(system_msg, user_msg, f"structure_{uuid.uuid4()}")
            logging.info(f"NVIDIA NIM response received, length: {len(response)}")
            
            # Parse JSON from response
            try:
                structure_data = json.loads(response)
            except json.JSONDecodeError as je:
                logging.warning(f"JSON parse failed, trying to extract: {str(je)}")
                import re
                json_match = re.search(r'\{[\s\S]*\}', response)
                if json_match:
                    try:
                        structure_data = json.loads(json_match.group())
                    except:
                        # If still fails, wrap the response
                        structure_data = {
                            "market_definition": response[:500],
                            "raw_response": response
                        }
                else:
                    structure_data = {"raw_response": response}
        
        except HTTPException as he:
            logging.error(f"HTTPException in structure: {he.status_code} - {he.detail}")
            # If budget exceeded (402), use demo data
            if he.status_code == 402 or USE_DEMO_MODE != 'never':
                logging.info("Using demo data due to budget constraints or demo mode enabled")
                structure_data = {
                    "market_definition": f"{input_data.market_name} encompasses all products, services, and technologies within the defined scope, analyzed across specified geographic regions and market segments.",
                    "in_scope": [
                        "Core products and services directly related to the market",
                        "Related technologies and platforms",
                        "Direct market participants and competitors",
                        "Primary customer segments and use cases"
                    ],
                    "out_of_scope": [
                        "Indirect or tangentially related markets",
                        "Substitute products from different industries",
                        "Adjacent markets unless specifically mentioned",
                        "Historical segments no longer active"
                    ],
                    "segment_hierarchy": {
                        "level_1": ["Premium Segment", "Mid-Market Segment", "Budget Segment"],
                        "level_2": {
                            "Premium Segment": ["Enterprise", "High-End Consumer"],
                            "Mid-Market Segment": ["SMB", "Mass Market Consumer"],
                            "Budget Segment": ["Entry-Level Business", "Price-Conscious Consumer"]
                        }
                    },
                    "geographic_hierarchy": {
                        "regions": ["Asia-Pacific", "Europe", "North America", "Rest of World"],
                        "countries": {
                            "Asia-Pacific": input_data.countries if any(c in ["China", "Japan", "India", "South Korea"] for c in input_data.countries) else ["China", "Japan"],
                            "Europe": input_data.countries if any(c in ["United Kingdom", "Germany", "France", "European Union"] for c in input_data.countries) else ["European Union"],
                            "North America": input_data.countries if any(c in ["United States", "Canada"] for c in input_data.countries) else ["United States"],
                            "Rest of World": []
                        }
                    },
                    "demo_mode": True
                }
            else:
                raise
        
        # Create research record
        research = MarketResearch(
            market_structure={
                **input_data.model_dump(),
                **structure_data
            },
            status="quantitative_pending"
        )
        
        # Save to database
        doc = research.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        
        await db.market_research.insert_one(doc)
        
        return {
            "research_id": research.id,
            "market_structure": research.market_structure,
            "status": research.status,
            "demo_mode": structure_data.get("demo_mode", False)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error in create_market_structure: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to generate structure: {str(e)}")

@api_router.post("/research/quantitative")
async def create_quantitative_model(input_data: QuantitativeModelInput):
    try:
        # Get existing research
        research_doc = await db.market_research.find_one({"id": input_data.research_id}, {"_id": 0})
        if not research_doc:
            raise HTTPException(status_code=404, detail="Research not found")
        
        market_structure = research_doc.get('market_structure', {})
        
        # Try AI generation first, fall back to demo data
        try:
            # Check if we should skip API and use demo mode
            if USE_DEMO_MODE == 'always':
                raise HTTPException(status_code=402, detail="Demo mode enabled")
            
            system_msg = """You are a quantitative market analyst. Generate detailed market sizing with historical and forecast data.
        
Provide response in JSON format:
{
  "market_estimation": {
    "top_down": {"value": 0, "methodology": ""},
    "bottom_up": {"value": 0, "methodology": ""},
    "triangulated": {"value": 0, "rationale": ""}
  },
  "scenarios": {
    "conservative": {"market_size": 0, "cagr": 0},
    "base_case": {"market_size": 0, "cagr": 0},
    "aggressive": {"market_size": 0, "cagr": 0}
  },
  "historical_data": [{"year": 2020, "value": 0}],
  "forecast_data": [{"year": 2025, "value": 0}],
  "segment_distribution": [{"segment": "name", "share_percent": 0, "value": 0}],
  "regional_distribution": [{"region": "name", "share_percent": 0, "value": 0}],
  "assumptions": []
}"""
        
            user_msg = f"""Generate quantitative market model for:

Market: {market_structure.get('market_name')}
Base Year: {market_structure.get('base_year')}
Currency: {market_structure.get('currency')}
Scenario: {input_data.scenario}
Confirmed Market Size: {input_data.confirmed_market_size or 'Not provided - estimate'}

Segments: {json.dumps(market_structure.get('segment_hierarchy', {}))}
Regions: {json.dumps(market_structure.get('geographic_hierarchy', {}))}

Provide 6 years historical data and 8 years forecast. Ensure all numbers are consistent and add up correctly."""
        
            response = await call_nvidia_nim(system_msg, user_msg, f"quant_{input_data.research_id}")
            
            # Parse JSON
            try:
                quant_data = json.loads(response)
            except:
                import re
                json_match = re.search(r'\{[\s\S]*\}', response)
                if json_match:
                    quant_data = json.loads(json_match.group())
                else:
                    quant_data = {"raw_response": response}
        
        except HTTPException as he:
            if he.status_code == 402 or USE_DEMO_MODE != 'never':
                logging.info("Using demo quantitative data due to budget constraints or demo mode enabled")
                quant_data = generate_mock_quantitative_model(
                    market_structure.get('market_name', 'Market'),
                    market_structure.get('base_year', 2024),
                    market_structure.get('currency', 'USD')
                )
                quant_data["demo_mode"] = True
            else:
                raise
        
        # Update research
        await db.market_research.update_one(
            {"id": input_data.research_id},
            {
                "$set": {
                    "quantitative_model": quant_data,
                    "status": "strategic_pending",
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
            }
        )
        
        return {
            "research_id": input_data.research_id,
            "quantitative_model": quant_data,
            "status": "strategic_pending",
            "demo_mode": quant_data.get("demo_mode", False)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error in create_quantitative_model: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/research/strategic")
async def create_strategic_report(input_data: StrategicReportInput):
    try:
        # Get existing research
        research_doc = await db.market_research.find_one({"id": input_data.research_id}, {"_id": 0})
        if not research_doc:
            raise HTTPException(status_code=404, detail="Research not found")
        
        market_structure = research_doc.get('market_structure') or {}
        quant_model = research_doc.get('quantitative_model') or {}
        
        # Check if quantitative model exists
        if not quant_model or not quant_model.get('scenarios'):
            raise HTTPException(
                status_code=400,
                detail="Quantitative model must be completed before generating strategic report"
            )
        
        system_msg = """You are a senior strategy consultant at a top-tier consulting firm. Write a consulting-grade strategic market intelligence report.
        
Take clear positions. Highlight trade-offs. Identify winners and losers. Avoid generic statements.
        
Provide response in JSON format with these sections:
{
  "executive_summary": "",
  "market_thesis": "",
  "market_economics": {"profit_pools": "", "cost_structure": "", "margins": ""},
  "competitive_intelligence": [{"company": "", "strategy": "", "position": ""}],
  "customer_personas": [{"name": "", "characteristics": "", "revenue_potential": ""}],
  "trends_and_forces": [],
  "swot_analysis": {"strengths": [], "weaknesses": [], "opportunities": [], "threats": []},
  "porters_five_forces": {"buyer_power": "", "supplier_power": "", "competitive_rivalry": "", "threat_of_substitutes": "", "threat_of_new_entry": ""},
  "pricing_strategy": "",
  "go_to_market": "",
  "risk_analysis": [],
  "market_entry_strategy": "",
  "winner_vs_loser": {"winners": [], "losers": []},
  "contrarian_insights": [],
  "strategic_recommendation": ""
}"""
        
        user_msg = f"""Write strategic intelligence report for:

Market: {market_structure.get('market_name', 'Unknown Market')}

Market Size Data:
{json.dumps(quant_model.get('scenarios', {}), indent=2)}

Segment Distribution:
{json.dumps(quant_model.get('segment_distribution', []), indent=2)}

Regional Distribution:
{json.dumps(quant_model.get('regional_distribution', []), indent=2)}

Write a comprehensive strategic report using ONLY the data provided. No new numbers."""
        
        try:
            # Check if we should skip API and use demo mode
            if USE_DEMO_MODE == 'always':
                raise HTTPException(status_code=402, detail="Demo mode enabled")
            
            response = await call_nvidia_nim(system_msg, user_msg, f"strategic_{input_data.research_id}")
            
            # Parse JSON
            try:
                strategic_data = json.loads(response)
            except:
                import re
                json_match = re.search(r'\{[\s\S]*\}', response)
                if json_match:
                    strategic_data = json.loads(json_match.group())
                else:
                    strategic_data = {"raw_response": response}
        
        except HTTPException as he:
            if he.status_code == 402 or USE_DEMO_MODE != 'never':
                logging.info("Using demo strategic data due to budget constraints or demo mode enabled")
                strategic_data = generate_mock_strategic_report(market_structure.get('market_name', 'Market'))
                strategic_data["demo_mode"] = True
            else:
                raise
        
        # Update research
        await db.market_research.update_one(
            {"id": input_data.research_id},
            {
                "$set": {
                    "strategic_report": strategic_data,
                    "status": "audit_pending",
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
            }
        )
        
        return {
            "research_id": input_data.research_id,
            "strategic_report": strategic_data,
            "status": "audit_pending",
            "demo_mode": strategic_data.get("demo_mode", False)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error in create_strategic_report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Strategic report generation error: {str(e)}")

@api_router.post("/research/audit")
async def create_qa_audit(input_data: QAuditInput):
    try:
        # Get existing research
        research_doc = await db.market_research.find_one({"id": input_data.research_id}, {"_id": 0})
        if not research_doc:
            raise HTTPException(status_code=404, detail="Research not found")
        
        market_structure = research_doc.get('market_structure', {})
        quant_model = research_doc.get('quantitative_model', {})
        strategic_report = research_doc.get('strategic_report', {})
        
        system_msg = """You are a market research QA auditor. Check for numerical consistency, logical coherence, and quality issues.
        
Provide response in JSON format:
{
  "issues_found": [{"severity": "high/medium/low", "issue": "", "location": ""}],
  "suggested_corrections": [],
  "consistency_score": 0,
  "numerical_checks": {"passed": [], "failed": []},
  "logical_checks": {"passed": [], "failed": []},
  "overall_assessment": "",
  "approval_status": "approved/needs_revision"
}"""
        
        user_msg = f"""Audit this market research report:

Market: {market_structure.get('market_name')}

Quantitative Model:
{json.dumps(quant_model, indent=2)[:3000]}

Strategic Report Summary:
{json.dumps(strategic_report, indent=2)[:2000]}

Check for:
1. Do segments add up to total?
2. Do regions add up to total?
3. Are CAGRs mathematically correct?
4. Are there contradictions between data and narrative?
5. Are assumptions realistic?

Provide consistency score 0-100."""
        
        try:
            # Check if we should skip API and use demo mode
            if USE_DEMO_MODE == 'always':
                raise HTTPException(status_code=402, detail="Demo mode enabled")
            
            response = await call_nvidia_nim(system_msg, user_msg, f"audit_{input_data.research_id}")
            
            # Parse JSON
            try:
                audit_data = json.loads(response)
            except:
                import re
                json_match = re.search(r'\{[\s\S]*\}', response)
                if json_match:
                    audit_data = json.loads(json_match.group())
                else:
                    audit_data = {"raw_response": response}
        
        except HTTPException as he:
            if he.status_code == 402 or USE_DEMO_MODE != 'never':
                logging.info("Using demo audit data due to budget constraints or demo mode enabled")
                audit_data = generate_mock_qa_audit()
                audit_data["demo_mode"] = True
            else:
                raise
        
        # Update research
        await db.market_research.update_one(
            {"id": input_data.research_id},
            {
                "$set": {
                    "qa_audit": audit_data,
                    "status": "completed",
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
            }
        )
        
        return {
            "research_id": input_data.research_id,
            "qa_audit": audit_data,
            "status": "completed",
            "demo_mode": audit_data.get("demo_mode", False)
        }
        
    except Exception as e:
        logging.error(f"Error in create_qa_audit: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/list")
async def list_research():
    try:
        research_list = await db.market_research.find(
            {},
            {"_id": 0, "id": 1, "market_structure.market_name": 1, "created_at": 1, "status": 1}
        ).sort("created_at", -1).to_list(100)
        
        result = []
        for item in research_list:
            result.append({
                "id": item.get("id"),
                "market_name": item.get("market_structure", {}).get("market_name", "Unknown"),
                "created_at": item.get("created_at"),
                "status": item.get("status")
            })
        
        return result
        
    except Exception as e:
        logging.error(f"Error in list_research: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/{research_id}")
async def get_research(research_id: str):
    try:
        research_doc = await db.market_research.find_one({"id": research_id}, {"_id": 0})
        if not research_doc:
            raise HTTPException(status_code=404, detail="Research not found")
        
        return research_doc
        
    except Exception as e:
        logging.error(f"Error in get_research: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/{research_id}/pdf")
async def export_pdf(research_id: str):
    try:
        research_doc = await db.market_research.find_one({"id": research_id}, {"_id": 0})
        if not research_doc:
            raise HTTPException(status_code=404, detail="Research not found")
        
        # Create PDF
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#002FA7'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        market_structure = research_doc.get('market_structure') or {}
        market_name = market_structure.get('market_name', 'Market Research')
        story.append(Paragraph(f"Market Intelligence Report: {market_name}", title_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Report Status
        story.append(Paragraph(f"Status: {research_doc.get('status', 'Unknown')}", styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
        
        # Market Structure Info
        if market_structure:
            story.append(Paragraph("Market Structure", styles['Heading2']))
            story.append(Paragraph(f"Scope: {market_structure.get('scope', 'N/A')}", styles['BodyText']))
            story.append(Paragraph(f"Base Year: {market_structure.get('base_year', 'N/A')}", styles['BodyText']))
            story.append(Paragraph(f"Currency: {market_structure.get('currency', 'N/A')}", styles['BodyText']))
            story.append(Spacer(1, 0.3*inch))
        
        # Executive Summary
        strategic_report = research_doc.get('strategic_report') or {}
        if strategic_report.get('executive_summary'):
            story.append(Paragraph("Executive Summary", styles['Heading2']))
            exec_summary = strategic_report['executive_summary']
            # Truncate if too long
            if len(exec_summary) > 2000:
                exec_summary = exec_summary[:2000] + "..."
            story.append(Paragraph(exec_summary, styles['BodyText']))
            story.append(Spacer(1, 0.3*inch))
        
        # Market Size
        quant_model = research_doc.get('quantitative_model') or {}
        if quant_model.get('scenarios'):
            story.append(Paragraph("Market Size Scenarios", styles['Heading2']))
            scenarios = quant_model['scenarios']
            for scenario, data in scenarios.items():
                if isinstance(data, dict):
                    market_size = data.get('market_size', 'N/A')
                    cagr = data.get('cagr', 'N/A')
                    story.append(Paragraph(
                        f"{scenario.replace('_', ' ').title()}: Market Size: {market_size}, CAGR: {cagr}%",
                        styles['BodyText']
                    ))
            story.append(Spacer(1, 0.3*inch))
        
        # QA Score
        qa_audit = research_doc.get('qa_audit') or {}
        if qa_audit.get('consistency_score') is not None:
            story.append(Paragraph("Quality Audit", styles['Heading2']))
            story.append(Paragraph(
                f"Consistency Score: {qa_audit['consistency_score']}/100",
                styles['BodyText']
            ))
            story.append(Spacer(1, 0.3*inch))
        
        # If no data available
        if not strategic_report and not quant_model:
            story.append(Paragraph(
                "Report generation is in progress. Please complete all steps to see full data.",
                styles['BodyText']
            ))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        
        return StreamingResponse(
            buffer,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=market_research_{research_id}.pdf"}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error in export_pdf: {str(e)}")
        raise HTTPException(status_code=500, detail=f"PDF generation error: {str(e)}")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()