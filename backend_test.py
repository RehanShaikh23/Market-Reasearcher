import requests
import sys
import json
import time
from datetime import datetime

class MarketIntelligenceAPITester:
    def __init__(self, base_url="https://consulting-reports-1.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.research_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, timeout=30):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=timeout)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=timeout)

            print(f"   Status: {response.status_code}")
            
            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    print(f"   Response keys: {list(response_data.keys()) if isinstance(response_data, dict) else 'Non-dict response'}")
                    return True, response_data
                except:
                    return True, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    error_detail = response.json()
                    print(f"   Error: {error_detail}")
                except:
                    print(f"   Error: {response.text[:200]}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        success, response = self.run_test(
            "Root API Endpoint",
            "GET",
            "",
            200
        )
        return success

    def test_market_structure_creation(self):
        """Test market structure creation"""
        test_data = {
            "market_name": "Global Electric Vehicle Market",
            "scope": "Global",
            "countries": ["United States", "China", "European Union", "Japan"],
            "segmentation": "By vehicle type, price range, and technology",
            "base_year": 2024,
            "currency": "USD",
            "calculate_tam_sam_som": True,
            "market_definition": "Electric vehicles including BEV and PHEV",
            "in_scope": "Battery electric vehicles, Plug-in hybrid vehicles",
            "out_of_scope": "Conventional hybrid vehicles, ICE vehicles"
        }
        
        success, response = self.run_test(
            "Market Structure Creation",
            "POST",
            "research/structure",
            200,
            data=test_data,
            timeout=60  # AI processing takes time
        )
        
        if success and 'research_id' in response:
            self.research_id = response['research_id']
            print(f"   Research ID: {self.research_id}")
            return True
        return False

    def test_quantitative_model_creation(self):
        """Test quantitative model creation"""
        if not self.research_id:
            print("❌ Skipping quantitative test - no research_id")
            return False
            
        test_data = {
            "research_id": self.research_id,
            "confirmed_market_size": 500000,  # 500B USD
            "scenario": "base_case"
        }
        
        success, response = self.run_test(
            "Quantitative Model Creation",
            "POST",
            "research/quantitative",
            200,
            data=test_data,
            timeout=60
        )
        return success

    def test_strategic_report_creation(self):
        """Test strategic report creation"""
        if not self.research_id:
            print("❌ Skipping strategic test - no research_id")
            return False
            
        test_data = {
            "research_id": self.research_id
        }
        
        success, response = self.run_test(
            "Strategic Report Creation",
            "POST",
            "research/strategic",
            200,
            data=test_data,
            timeout=90  # Strategic analysis takes longer
        )
        return success

    def test_qa_audit_creation(self):
        """Test QA audit creation"""
        if not self.research_id:
            print("❌ Skipping audit test - no research_id")
            return False
            
        test_data = {
            "research_id": self.research_id
        }
        
        success, response = self.run_test(
            "QA Audit Creation",
            "POST",
            "research/audit",
            200,
            data=test_data,
            timeout=60
        )
        return success

    def test_research_list(self):
        """Test research list endpoint"""
        success, response = self.run_test(
            "Research List",
            "GET",
            "research/list",
            200
        )
        
        if success and isinstance(response, list):
            print(f"   Found {len(response)} research items")
            return True
        return success

    def test_research_detail(self):
        """Test research detail endpoint"""
        if not self.research_id:
            print("❌ Skipping detail test - no research_id")
            return False
            
        success, response = self.run_test(
            "Research Detail",
            "GET",
            f"research/{self.research_id}",
            200
        )
        
        if success:
            print(f"   Status: {response.get('status', 'unknown')}")
            return True
        return False

    def test_pdf_export(self):
        """Test PDF export endpoint"""
        if not self.research_id:
            print("❌ Skipping PDF test - no research_id")
            return False
            
        url = f"{self.api_url}/research/{self.research_id}/pdf"
        print(f"\n🔍 Testing PDF Export...")
        print(f"   URL: {url}")
        
        try:
            response = requests.get(url, timeout=30)
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                content_type = response.headers.get('content-type', '')
                if 'pdf' in content_type.lower():
                    print(f"✅ Passed - PDF generated successfully")
                    print(f"   Content-Type: {content_type}")
                    print(f"   Size: {len(response.content)} bytes")
                    self.tests_passed += 1
                    return True
                else:
                    print(f"❌ Failed - Wrong content type: {content_type}")
            else:
                print(f"❌ Failed - Status: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            
        self.tests_run += 1
        return False

def main():
    print("🚀 Starting Market Intelligence System API Tests")
    print("=" * 60)
    
    tester = MarketIntelligenceAPITester()
    
    # Test sequence
    tests = [
        ("Root Endpoint", tester.test_root_endpoint),
        ("Market Structure", tester.test_market_structure_creation),
        ("Quantitative Model", tester.test_quantitative_model_creation),
        ("Strategic Report", tester.test_strategic_report_creation),
        ("QA Audit", tester.test_qa_audit_creation),
        ("Research List", tester.test_research_list),
        ("Research Detail", tester.test_research_detail),
        ("PDF Export", tester.test_pdf_export)
    ]
    
    for test_name, test_func in tests:
        try:
            test_func()
            # Add delay between AI-heavy operations
            if "Creation" in test_name:
                print("   Waiting 2 seconds before next test...")
                time.sleep(2)
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {str(e)}")
            tester.tests_run += 1
    
    # Print results
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {tester.tests_passed}/{tester.tests_run} passed")
    
    if tester.research_id:
        print(f"🔗 Created Research ID: {tester.research_id}")
    
    success_rate = (tester.tests_passed / tester.tests_run * 100) if tester.tests_run > 0 else 0
    print(f"📈 Success Rate: {success_rate:.1f}%")
    
    return 0 if tester.tests_passed == tester.tests_run else 1

if __name__ == "__main__":
    sys.exit(main())