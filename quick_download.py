"""
Debug script: Let's see exactly what the server returns and try different approaches.
"""
import requests

cookie = "JSESSIONID=XZerRfNcJ48Y72QVtJ8WP0UYh2YbhYudhQr8Q1OU.g160173w"

# Try multiple URLs
urls_to_try = [
    "https://g05.digialm.com/ASMCandidateDashboard/downloadPDF",
    "https://g05.digialm.com/EForms/loginAction.do?subAction=ValidateUser&frameworkCall=1&formId=2000073&orgId=32386",
    "https://g05.digialm.com/EForms/loginAction.do",
]

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Cookie": cookie,
})

for url in urls_to_try:
    print(f"\n{'='*60}")
    print(f"URL: {url}")
    print(f"{'='*60}")
    try:
        resp = session.get(url, timeout=30, allow_redirects=True)
        print(f"Status: {resp.status_code}")
        print(f"Content-Type: {resp.headers.get('Content-Type', 'N/A')}")
        print(f"Content-Length: {len(resp.content)} bytes")
        print(f"Final URL: {resp.url}")
        print(f"\nResponse body (first 1000 chars):")
        print("-" * 40)
        print(resp.text[:1000])
        print("-" * 40)
    except Exception as e:
        print(f"Error: {e}")

# Also try the login POST to see if we can re-login
print(f"\n{'='*60}")
print("Trying LOGIN POST...")
print(f"{'='*60}")
login_data = {
    "userId": "CT20264901403",
    "password": "Amma@1234",
    "subAction": "ValidateUser",
    "frameworkCall": "1",
    "formId": "2000073",
    "orgId": "32386",
}
resp = session.post(
    "https://g05.digialm.com/EForms/loginAction.do",
    data=login_data,
    timeout=30,
    allow_redirects=True
)
print(f"Status: {resp.status_code}")
print(f"Content-Type: {resp.headers.get('Content-Type', 'N/A')}")
print(f"Final URL: {resp.url}")
print(f"Cookies after login: {dict(session.cookies)}")
print(f"\nResponse (first 1500 chars):")
print("-" * 40)
print(resp.text[:1500])
print("-" * 40)

# If login worked, try downloading
if resp.status_code == 200 and "session expired" not in resp.text.lower():
    print("\n\nLogin might have worked! Trying download...")
    resp2 = session.get("https://g05.digialm.com/ASMCandidateDashboard/downloadPDF", timeout=60)
    print(f"Download Status: {resp2.status_code}")
    print(f"Content-Type: {resp2.headers.get('Content-Type', 'N/A')}")
    print(f"Size: {len(resp2.content)} bytes")
    if b"%PDF" in resp2.content[:10]:
        with open(r"c:\Users\prava\OneDrive\Desktop\pocket fm\TCS_NQT_AdmitCard_CT20264901403.pdf", "wb") as f:
            f.write(resp2.content)
        print("SUCCESS!! PDF DOWNLOADED!")
    else:
        print(f"Response: {resp2.text[:500]}")
