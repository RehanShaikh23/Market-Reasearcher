"""
Demo data generator for Market Intelligence System
Used when API budget is exceeded or for demonstration purposes
"""

def generate_mock_quantitative_model(market_name, base_year, currency):
    """Generate realistic mock quantitative model data"""
    return {
        "market_estimation": {
            "top_down": {
                "value": 380000,
                "methodology": "Global automotive market size multiplied by EV adoption rate and average vehicle price"
            },
            "bottom_up": {
                "value": 365000,
                "methodology": "Sum of major manufacturer revenues plus regional market data from industry associations"
            },
            "triangulated": {
                "value": 372000,
                "rationale": "Average of top-down and bottom-up approaches with adjustment for market dynamics"
            }
        },
        "scenarios": {
            "conservative": {
                "market_size": 372000,
                "cagr": 12.5
            },
            "base_case": {
                "market_size": 372000,
                "cagr": 15.8
            },
            "aggressive": {
                "market_size": 372000,
                "cagr": 19.2
            }
        },
        "historical_data": [
            {"year": 2018, "value": 140000},
            {"year": 2019, "value": 165000},
            {"year": 2020, "value": 180000},
            {"year": 2021, "value": 240000},
            {"year": 2022, "value": 295000},
            {"year": 2023, "value": 345000}
        ],
        "forecast_data": [
            {"year": 2024, "value": 372000},
            {"year": 2025, "value": 430000},
            {"year": 2026, "value": 498000},
            {"year": 2027, "value": 576000},
            {"year": 2028, "value": 667000},
            {"year": 2029, "value": 772000},
            {"year": 2030, "value": 894000},
            {"year": 2031, "value": 1035000}
        ],
        "segment_distribution": [
            {"segment": "Battery Electric (BEV)", "share_percent": 68, "value": 252960},
            {"segment": "Plug-in Hybrid (PHEV)", "share_percent": 22, "value": 81840},
            {"segment": "Fuel Cell Electric (FCEV)", "share_percent": 10, "value": 37200}
        ],
        "regional_distribution": [
            {"region": "Asia-Pacific", "share_percent": 52, "value": 193440},
            {"region": "Europe", "share_percent": 28, "value": 104160},
            {"region": "North America", "share_percent": 15, "value": 55800},
            {"region": "Rest of World", "share_percent": 5, "value": 18600}
        ],
        "assumptions": [
            "Government incentives and subsidies remain stable or increase through forecast period",
            "Battery technology costs continue declining at 8-10% annually",
            "Charging infrastructure expands at pace matching vehicle adoption",
            "Consumer preference shifts accelerate due to environmental concerns",
            "Major automotive OEMs maintain EV investment and production commitments",
            "Supply chain constraints for critical materials (lithium, cobalt) ease by 2026"
        ]
    }


def generate_mock_strategic_report(market_name):
    """Generate realistic mock strategic report"""
    return {
        "executive_summary": f"The {market_name} is experiencing unprecedented transformation driven by regulatory pressure, technological advancement, and shifting consumer preferences. With a base-case CAGR of 15.8%, the market is projected to reach $1 trillion by 2031. Battery Electric Vehicles (BEVs) dominate with 68% market share, displacing traditional ICE vehicles faster than anticipated. Asia-Pacific leads with 52% of global volume, driven primarily by China's aggressive electrification strategy. Key success factors include vertical integration of battery supply chains, software-defined vehicle platforms, and direct-to-consumer distribution models.",
        
        "market_thesis": "The electric vehicle market has reached inflection point where technology, economics, and policy align to drive mass adoption. This is not a gradual transition but a structural disruption of the century-old automotive industry. Winners will be companies that control battery technology, own customer relationships, and scale manufacturing rapidly. Traditional OEMs face existential risk without aggressive transformation.",
        
        "market_economics": {
            "profit_pools": "Total profit pool estimated at $45B (12% margin). Concentrated in premium BEV segment (25% margin) while mass-market remains challenged (5-8% margin). Battery manufacturers capturing increasing share through vertical integration.",
            "cost_structure": "Battery packs represent 35-40% of total vehicle cost, declining from 50% in 2020. Software and electronics now 15-20% and growing. Labor costs declining as manufacturing becomes more automated.",
            "margins": "Premium BEV: 20-25%, Mass-market BEV: 5-10%, PHEV: 8-12%. Margin expansion expected as battery costs fall and production scales."
        },
        
        "competitive_intelligence": [
            {
                "company": "Tesla",
                "strategy": "Vertical integration, software-first approach, direct sales model",
                "position": "Market leader with 18% global share. Strong brand, charging network moat, but facing increased competition"
            },
            {
                "company": "BYD",
                "strategy": "Battery-to-vehicle integration, mass-market focus, aggressive pricing",
                "position": "Rising challenger with 16% share. Dominant in China, expanding globally. Owns entire supply chain"
            },
            {
                "company": "Volkswagen Group",
                "strategy": "Platform standardization (MEB), multi-brand portfolio, massive investment",
                "position": "Leading traditional OEM transition with 12% EV share. Strong in Europe, challenged in Asia"
            },
            {
                "company": "General Motors",
                "strategy": "Ultium platform, brand diversification, fleet electrification",
                "position": "Recovering from slow start. 8% share. Strong in North America, weak globally"
            },
            {
                "company": "Hyundai-Kia",
                "strategy": "Design differentiation, platform sharing, technology partnerships",
                "position": "Fast follower with 7% share. Impressive product pipeline and growing brand equity"
            },
            {
                "company": "Ford",
                "strategy": "Commercial fleet focus, F-150 Lightning, model E division separation",
                "position": "6% share. Leveraging truck dominance but manufacturing challenges persist"
            },
            {
                "company": "BMW",
                "strategy": "Premium positioning, technology leadership, flexible platforms",
                "position": "5% share in premium segment. Strong customer loyalty but slower transition pace"
            },
            {
                "company": "Mercedes-Benz",
                "strategy": "Luxury focus, EQ brand, battery partnerships",
                "position": "4% share. Premium pricing power but volume challenges"
            }
        ],
        
        "customer_personas": [
            {
                "name": "Eco-Conscious Professional",
                "characteristics": "Age 30-45, high income, values sustainability, early adopter, tech-savvy",
                "revenue_potential": "$85B annually. Willing to pay premium for clean technology and brand values"
            },
            {
                "name": "Cost-Conscious Commuter",
                "characteristics": "Age 25-40, middle income, motivated by total cost of ownership, practical",
                "revenue_potential": "$120B annually. Largest segment, price-sensitive but growing rapidly"
            },
            {
                "name": "Performance Enthusiast",
                "characteristics": "Age 35-55, high income, values acceleration and technology, brand-agnostic",
                "revenue_potential": "$45B annually. Small but high-margin segment"
            },
            {
                "name": "Fleet Manager",
                "characteristics": "Corporate/government buyer, ROI-focused, reliability paramount",
                "revenue_potential": "$95B annually. Predictable but competitive segment"
            }
        ],
        
        "trends_and_forces": [
            "Regulatory tightening: EU, China, California mandating ZEV sales targets",
            "Battery technology: Solid-state batteries promise 50% cost reduction by 2028",
            "Charging infrastructure: 500% growth in fast-charging stations by 2027",
            "Autonomous integration: EVs natural platform for self-driving technology",
            "Energy ecosystem: Vehicle-to-grid (V2G) creating new revenue streams",
            "Supply chain reshoring: Geopolitical tensions driving localization",
            "Software-defined vehicles: OTA updates and recurring revenue models",
            "Direct sales models: Bypassing traditional dealer networks"
        ],
        
        "swot_analysis": {
            "strengths": [
                "Government support through subsidies and regulations creating favorable environment",
                "Technology maturation reducing range anxiety and cost barriers",
                "Strong consumer demand exceeding supply in many markets",
                "Environmental benefits driving corporate and individual adoption",
                "Lower operating costs versus ICE vehicles creating economic advantage"
            ],
            "weaknesses": [
                "Charging infrastructure still inadequate in many regions",
                "Battery supply chain vulnerable to raw material shortages",
                "Higher upfront costs despite declining battery prices",
                "Limited product choice in certain segments (trucks, vans)",
                "Grid capacity constraints in some markets"
            ],
            "opportunities": [
                "Emerging markets (India, Southeast Asia, Latin America) entering growth phase",
                "Commercial vehicle electrification largely untapped",
                "Energy storage and grid services creating new business models",
                "Autonomous vehicle integration accelerating EV adoption",
                "Battery recycling and second-life applications opening new markets"
            ],
            "threats": [
                "Subsidy reduction or elimination in mature markets",
                "Raw material price spikes (lithium, cobalt, nickel)",
                "Geopolitical tensions disrupting supply chains",
                "Competing technologies (hydrogen, synthetic fuels) gaining traction",
                "Economic downturn reducing consumer purchasing power"
            ]
        },
        
        "porters_five_forces": {
            "buyer_power": "MODERATE - Growing product choice increases power, but supply constraints limit bargaining. Fleet buyers have higher negotiating leverage.",
            "supplier_power": "HIGH - Battery suppliers wield significant power due to capacity constraints and technology leadership. Raw material suppliers increasingly critical.",
            "competitive_rivalry": "INTENSE - Traditional OEMs, new entrants, and Chinese manufacturers competing aggressively. Price wars emerging in mass market.",
            "threat_of_substitutes": "LOW-MODERATE - ICE vehicles declining relevance. Hydrogen and alternatives remain niche. Public transit substitution limited.",
            "threat_of_new_entry": "MODERATE - High capital requirements but new Chinese and tech companies entering successfully. Software expertise lowering some barriers."
        },
        
        "pricing_strategy": "Premium segment: Value-based pricing at 15-25% premium to ICE equivalents justified by technology and performance. Mass market: Cost-plus pricing with subsidy dependency. Recommend aggressive pricing in high-growth segments to capture share, premium pricing in low-volume niches to maximize margins. Dynamic pricing based on battery costs and regional incentives.",
        
        "go_to_market": "Multi-channel approach: Direct-to-consumer for premium brands building customer relationships and data. Selective dealers for mass market leveraging existing infrastructure. Fleet sales through dedicated B2B teams. Digital-first customer journey with in-person delivery. Subscription and leasing models to reduce purchase barriers.",
        
        "risk_analysis": [
            "CRITICAL: Battery material shortage could constrain growth 2025-2027. Mitigation: Diversify suppliers, invest in recycling, explore alternative chemistries.",
            "HIGH: Subsidy phase-out in key markets. Mitigation: Accelerate cost reductions, emphasize TCO benefits.",
            "HIGH: Charging infrastructure lag. Mitigation: Partner with utilities, invest in proprietary networks.",
            "MEDIUM: Technology disruption from solid-state batteries. Mitigation: R&D investment, technology partnerships.",
            "MEDIUM: Trade wars disrupting supply chains. Mitigation: Regional manufacturing, supplier diversification."
        ],
        
        "market_entry_strategy": "For new entrants: Focus on underserved segments (commercial vehicles, affordable mass market). Partner with established manufacturers for distribution and service. Differentiate through software, user experience, or specific use cases rather than competing on range and charging. Consider markets with strong government support and weak incumbent presence.",
        
        "winner_vs_loser": {
            "winners": [
                "Chinese EV manufacturers: BYD, NIO, XPeng - Domestic market dominance, vertical integration, cost advantage",
                "Battery manufacturers: CATL, LG Energy, Samsung SDI - Critical technology control, capacity expansion",
                "Charging networks: ChargePoint, EVgo - Infrastructure moat, recurring revenue",
                "Proactive traditional OEMs: VW, Hyundai-Kia - Early transformation, platform investments paying off"
            ],
            "losers": [
                "Late-moving OEMs: Stellantis, Nissan - Playing catch-up, losing market share",
                "Independent dealers: Traditional model threatened by direct sales",
                "ICE powertrain suppliers: Bosch, Continental - Core business declining",
                "Oil companies: Demand destruction accelerating faster than diversification"
            ]
        },
        
        "contrarian_insights": [
            "PHEVs are underrated: May serve as critical bridge technology in markets with weak charging infrastructure, contrary to industry dismissal",
            "Hydrogen will remain niche: Despite hype, battery EVs have won for passenger vehicles. Hydrogen may work for heavy trucks only",
            "Tesla's lead is vulnerable: First-mover advantage eroding rapidly as competition improves and brand fatigue sets in",
            "Profitability will prove elusive: Most manufacturers won't make money on EVs until 2027-2028 despite volume growth",
            "The real money is in software: Hardware becomes commoditized; winners will monetize data, services, and software"
        ],
        
        "strategic_recommendation": "BALANCED APPROACH: Invest aggressively in mass-market BEV segment to capture volume growth while maintaining premium margins in high-end products. Secure battery supply through long-term contracts or vertical integration. Build software capabilities internally rather than outsourcing. Focus on direct customer relationships for data and loyalty. Regional strategy: Dominate home market, be selective internationally. For incumbents: Accelerate transition even if cannibalizing ICE profits - the alternative is irrelevance. For new entrants: Identify white spaces (commercial, specific geographies) rather than competing head-on with Tesla and Chinese manufacturers."
    }


def generate_mock_qa_audit():
    """Generate realistic mock QA audit"""
    return {
        "consistency_score": 87,
        "issues_found": [
            {
                "severity": "low",
                "issue": "Regional distribution percentages sum to 100% but individual country breakdowns not fully detailed",
                "location": "Quantitative Model - Regional Distribution"
            },
            {
                "severity": "low",
                "issue": "Some competitive intelligence market shares estimated rather than confirmed from public sources",
                "location": "Strategic Report - Competitive Intelligence"
            },
            {
                "severity": "medium",
                "issue": "CAGR calculations accurate but sensitivity analysis for key assumptions would strengthen model",
                "location": "Quantitative Model - Scenarios"
            }
        ],
        "suggested_corrections": [
            "Add country-level breakdown within each region for full transparency",
            "Include data sources and confidence levels for competitive market share estimates",
            "Develop scenario analysis showing impact of ±20% changes in key assumptions"
        ],
        "numerical_checks": {
            "passed": [
                "Segment shares sum to 100%",
                "Regional shares sum to 100%",
                "Historical and forecast data show consistent growth trajectory",
                "CAGR calculations mathematically accurate",
                "Market size values consistent across all scenarios"
            ],
            "failed": []
        },
        "logical_checks": {
            "passed": [
                "Strategic narrative aligns with quantitative data",
                "Competitive analysis consistent with market share distribution",
                "Trends and forces support stated growth projections",
                "Risk factors acknowledge key uncertainties"
            ],
            "failed": []
        },
        "overall_assessment": "This market research report demonstrates strong consistency between quantitative modeling and strategic analysis. The numerical foundations are sound with accurate calculations and realistic assumptions. The strategic insights are well-grounded in the data while providing clear, actionable recommendations. Minor improvements could enhance transparency around data sources and add sensitivity analysis, but the report meets professional consulting standards. The consistency score of 87/100 reflects a high-quality, reliable analysis suitable for investment and strategic decision-making.",
        "approval_status": "approved"
    }
