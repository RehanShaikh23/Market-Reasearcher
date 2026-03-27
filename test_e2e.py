#!/usr/bin/env python3
"""
End-to-end test script for Market Intelligence System
Tests all 4 steps and PDF export
"""
import requests
import time
import json

# Get backend URL
with open('/app/frontend/.env', 'r') as f:
    for line in f:
        if line.startswith('REACT_APP_BACKEND_URL='):
            API_URL = line.strip().split('=')[1]
            break

API = f"{API_URL}/api"

print("=" * 60)
print("Market Intelligence System - End-to-End Test")
print("=" * 60)

# Step 1: Create Market Structure
print("\n[STEP 1] Creating Market Structure...")
try:
    response = requests.post(
        f"{API}/research/structure",
        json={
            "market_name": "E2E Test - Global Cloud Computing Market",
            "scope": "Global",
            "countries": ["United States", "China", "European Union", "India"],
            "segmentation": "By deployment model and service type",
            "base_year": 2024,
            "currency": "USD",
            "calculate_tam_sam_som": True
        },
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        research_id = data.get('research_id')
        demo_mode = data.get('demo_mode', False)
        print(f"✅ Step 1 SUCCESS")
        print(f"   Research ID: {research_id}")
        print(f"   Demo Mode: {demo_mode}")
        print(f"   Status: {data.get('status')}")
    else:
        print(f"❌ Step 1 FAILED: {response.status_code}")
        print(f"   Error: {response.text}")
        exit(1)
except Exception as e:
    print(f"❌ Step 1 FAILED with exception: {str(e)}")
    exit(1)

# Wait a moment
time.sleep(2)

# Step 2: Generate Quantitative Model
print("\n[STEP 2] Generating Quantitative Model...")
try:
    response = requests.post(
        f"{API}/research/quantitative",
        json={
            "research_id": research_id,
            "confirmed_market_size": None,
            "scenario": "base_case"
        },
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        demo_mode = data.get('demo_mode', False)
        print(f"✅ Step 2 SUCCESS")
        print(f"   Demo Mode: {demo_mode}")
        print(f"   Status: {data.get('status')}")
        
        # Check if quantitative data exists
        quant = data.get('quantitative_model', {})
        if quant.get('scenarios'):
            print(f"   Market Size (Base): ${quant['scenarios']['base_case']['market_size']:,.0f}M")
            print(f"   CAGR: {quant['scenarios']['base_case']['cagr']}%")
    else:
        print(f"❌ Step 2 FAILED: {response.status_code}")
        print(f"   Error: {response.text}")
        exit(1)
except Exception as e:
    print(f"❌ Step 2 FAILED with exception: {str(e)}")
    exit(1)

# Wait a moment
time.sleep(2)

# Step 3: Generate Strategic Report
print("\n[STEP 3] Generating Strategic Report...")
try:
    response = requests.post(
        f"{API}/research/strategic",
        json={"research_id": research_id},
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        demo_mode = data.get('demo_mode', False)
        print(f"✅ Step 3 SUCCESS")
        print(f"   Demo Mode: {demo_mode}")
        print(f"   Status: {data.get('status')}")
        
        # Check if strategic data exists
        strategic = data.get('strategic_report', {})
        if strategic.get('executive_summary'):
            print(f"   Executive Summary: {strategic['executive_summary'][:100]}...")
    else:
        print(f"❌ Step 3 FAILED: {response.status_code}")
        print(f"   Error: {response.text}")
        exit(1)
except Exception as e:
    print(f"❌ Step 3 FAILED with exception: {str(e)}")
    exit(1)

# Wait a moment
time.sleep(2)

# Step 4: Run QA Audit
print("\n[STEP 4] Running QA Audit...")
try:
    response = requests.post(
        f"{API}/research/audit",
        json={"research_id": research_id},
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        demo_mode = data.get('demo_mode', False)
        print(f"✅ Step 4 SUCCESS")
        print(f"   Demo Mode: {demo_mode}")
        print(f"   Status: {data.get('status')}")
        
        # Check QA audit data
        qa = data.get('qa_audit', {})
        if qa.get('consistency_score') is not None:
            print(f"   Consistency Score: {qa['consistency_score']}/100")
            print(f"   Approval: {qa.get('approval_status', 'N/A')}")
    else:
        print(f"❌ Step 4 FAILED: {response.status_code}")
        print(f"   Error: {response.text}")
        exit(1)
except Exception as e:
    print(f"❌ Step 4 FAILED with exception: {str(e)}")
    exit(1)

# Wait a moment
time.sleep(2)

# Verify Report Data
print("\n[VERIFY] Fetching Complete Report...")
try:
    response = requests.get(f"{API}/research/{research_id}", timeout=10)
    
    if response.status_code == 200:
        report = response.json()
        print(f"✅ Report Retrieved Successfully")
        print(f"   Market: {report.get('market_structure', {}).get('market_name')}")
        print(f"   Status: {report.get('status')}")
        print(f"   Has Market Structure: {bool(report.get('market_structure'))}")
        print(f"   Has Quantitative Model: {bool(report.get('quantitative_model'))}")
        print(f"   Has Strategic Report: {bool(report.get('strategic_report'))}")
        print(f"   Has QA Audit: {bool(report.get('qa_audit'))}")
    else:
        print(f"❌ Report Fetch FAILED: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ Report Fetch FAILED: {str(e)}")
    exit(1)

# Test PDF Export
print("\n[PDF EXPORT] Testing PDF Generation...")
try:
    response = requests.get(f"{API}/research/{research_id}/pdf", timeout=15)
    
    if response.status_code == 200:
        pdf_size = len(response.content)
        print(f"✅ PDF Export SUCCESS")
        print(f"   PDF Size: {pdf_size:,} bytes")
        
        # Save PDF for verification
        with open('/tmp/test_report.pdf', 'wb') as f:
            f.write(response.content)
        print(f"   PDF saved to: /tmp/test_report.pdf")
    else:
        print(f"❌ PDF Export FAILED: {response.status_code}")
        print(f"   Error: {response.text}")
        exit(1)
except Exception as e:
    print(f"❌ PDF Export FAILED: {str(e)}")
    exit(1)

print("\n" + "=" * 60)
print("✅ ALL TESTS PASSED - System Fully Functional!")
print("=" * 60)
print(f"\nReport ID: {research_id}")
print(f"View at: {API_URL}/report/{research_id}")
print("=" * 60)
