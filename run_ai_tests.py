import json
from playwright.sync_api import sync_playwright

# Load the AI-generated test cases
with open("test_cases.json", "r") as f:
    test_cases = json.load(f)

print(f"Loaded {len(test_cases)} test cases from AI\n")

results = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    for case in test_cases:
        page = browser.new_page()
        page.goto("https://parabank.parasoft.com/parabank/index.htm")

        # Fill in whatever username/password the AI generated for this case
        page.fill("input[name='username']", case["username"])
        page.fill("input[name='password']", case["password"])
        page.click("input[value='Log In']")
        page.wait_for_timeout(1500)

        # Check if login actually succeeded
        page_content = page.content()
        login_succeeded = "Accounts Overview" in page_content

        # Compare actual result to what the AI expected
        expected_pass = case["expected_result"] == "pass"
        test_passed = (login_succeeded == expected_pass)

        status = "✅ PASS" if test_passed else "❌ FAIL"
        print(f"{status} | {case['test_name']} ({case['category']}) — {case['description']}")

        results.append({
            "test_name": case["test_name"],
            "category": case["category"],
            "passed": test_passed
        })

        page.close()

    browser.close()

# Summary
total = len(results)
passed = sum(1 for r in results if r["passed"])
print(f"\n--- SUMMARY: {passed}/{total} tests behaved as expected ---")

# Save results
with open("test_results.json", "w") as f:
    json.dump(results, f, indent=2)
