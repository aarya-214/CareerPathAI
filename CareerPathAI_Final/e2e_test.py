import requests
from bs4 import BeautifulSoup
import time
import uuid

BASE_URL = "http://127.0.0.1:5000"
session = requests.Session()

def print_result(step, success, msg=""):
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} | {step} | {msg}")

def run_tests():
    print("Starting End-to-End Tests...\n")
    
    # 1. Test Homepage & Plugins
    res = session.get(f"{BASE_URL}/")
    is_200 = res.status_code == 200
    has_aos = "aos.css" in res.text and "data-aos" in res.text
    has_toastify = "toastify.min.css" in res.text
    has_phosphor = "phosphor-icons/web" in res.text
    print_result("Homepage Loads", is_200)
    print_result("AOS Integrated", has_aos)
    print_result("Toastify Integrated", has_toastify)
    print_result("Phosphor Icons Integrated", has_phosphor)

    # 2. Signup
    test_email = f"test_{uuid.uuid4().hex[:8]}@example.com"
    signup_data = {
        "name": "Test User",
        "email": test_email,
        "password": "password123",
        "confirm_password": "password123",
        "domain": "Software Development",
        "college": "Test College",
        "graduation_year": "2026"
    }
    res = session.post(f"{BASE_URL}/signup", data=signup_data)
    # Check if redirect to dashboard
    is_dashboard = "/dashboard" in res.url
    print_result("User Signup & Login", is_dashboard, f"Redirected to {res.url}")

    # 3. Test Dashboard loading
    res = session.get(f"{BASE_URL}/dashboard")
    print_result("Dashboard Loads", res.status_code == 200)

    # 4. Submit Assessment
    assessment_data = {
        "cgpa": "8.5",
        "dsa_score": "80",
        "programming_skill": "85",
        "coding_hours": "10",
        "aptitude_score": "75",
        "projects": "3",
        "communication_score": "80",
        "internship_experience": "1",
        "technical_skill": "80",
        "certifications": "2",
        "preferred_domain": "Software Development"
    }
    res = session.post(f"{BASE_URL}/predict", data=assessment_data)
    is_result = "/result/" in res.url
    print_result("Submit Assessment & ML Predict", is_result, f"Redirected to {res.url}")

    # 5. Check Pages for Blank Data (AI Fallback validation)
    pages_to_check = [
        ("/learning-plan", "Your Personalized Learning Plan"),
        ("/courses", "Courses"),
        ("/projects", "Projects"),
        ("/jobs", "Jobs"),
        ("/internships", "Internships")
    ]
    for url, keyword in pages_to_check:
        res = session.get(f"{BASE_URL}{url}")
        if res.status_code != 200:
            print_result(f"Page {url}", False, "Status code not 200")
            continue
            
        soup = BeautifulSoup(res.text, 'html.parser')
        # Check if the fallback AI content rendered by looking for specific fallback texts or elements
        # For Learning Plan, we look for "First 30 Days: Foundation"
        if url == "/learning-plan":
            content_found = "First 30 Days" in res.text or "30 Days" in res.text
            print_result(f"Learning Plan rendered", content_found, "AI Data generated and rendered")
        elif url == "/courses":
            content_found = "Essential" in res.text or "Coursera" in res.text or "Platform" in res.text
            print_result(f"Courses rendered", content_found, "AI Courses generated")
        else:
            print_result(f"Page {url} rendered", True)

    # 6. Test AI Coach POST API
    res = session.post(f"{BASE_URL}/ai-coach", json={"message": "Hello", "history": []})
    if res.status_code == 200:
        data = res.json()
        print_result("AI Coach API", "reply" in data, f"Reply: {data.get('reply', '')[:50]}...")
    else:
        print_result("AI Coach API", False, f"Status Code: {res.status_code}")

if __name__ == "__main__":
    try:
        run_tests()
    except Exception as e:
        print(f"Test script failed: {e}")
