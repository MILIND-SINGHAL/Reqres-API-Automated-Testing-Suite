"""
Automated Test Runner for Reqres API Test Suite
Milind Singhal (UID: 24BCS11065) - Chandigarh University
"""
import json
import time
import urllib.request
import urllib.error

BASE_URL = "https://reqres.in"
HEADERS = {
    "User-Agent": "PostmanRuntime/7.39.0",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

TEST_CASES = [
    {
        "id": 1,
        "name": "GET - Paginated User Directory",
        "method": "GET",
        "path": "/api/users?page=2",
        "body": None,
        "expected_status": 200,
        "assertions": lambda s, d, t: s == 200 and t < 2000 and d.get("page") == 2 and len(d.get("data", [])) > 0
    },
    {
        "id": 2,
        "name": "POST - User Creation and Payload Validation",
        "method": "POST",
        "path": "/api/users",
        "body": {"name": "Milind Singhal", "job": "Data Engineer"},
        "expected_status": 201,
        "assertions": lambda s, d, t: s == 201 and d.get("name") == "Milind Singhal" and "id" in d and "createdAt" in d
    },
    {
        "id": 3,
        "name": "PUT - Full Resource Modification",
        "method": "PUT",
        "path": "/api/users/2",
        "body": {"name": "Milind Singhal", "job": "Lead Platform Engineer"},
        "expected_status": 200,
        "assertions": lambda s, d, t: s == 200 and d.get("job") == "Lead Platform Engineer" and "updatedAt" in d
    },
    {
        "id": 4,
        "name": "DELETE - Resource Termination",
        "method": "DELETE",
        "path": "/api/users/2",
        "body": None,
        "expected_status": 204,
        "assertions": lambda s, d, t: s == 204
    },
    {
        "id": 5,
        "name": "POST - Negative Registration Fault",
        "method": "POST",
        "path": "/api/register",
        "body": {"email": "sydney@fife"},
        "expected_status": 400,
        "assertions": lambda s, d, t: s == 400 and d.get("error") == "Missing password"
    },
    {
        "id": 6,
        "name": "GET - Single User Not Found Boundary",
        "method": "GET",
        "path": "/api/users/23",
        "body": None,
        "expected_status": 404,
        "assertions": lambda s, d, t: s == 404 and (d == {} or isinstance(d, dict))
    },
    {
        "id": 7,
        "name": "PATCH - Partial Resource Update",
        "method": "PATCH",
        "path": "/api/users/2",
        "body": {"job": "Principal Cloud Architect"},
        "expected_status": 200,
        "assertions": lambda s, d, t: s == 200 and d.get("job") == "Principal Cloud Architect" and "updatedAt" in d
    },
    {
        "id": 8,
        "name": "POST - Login Successful & Token Persistence",
        "method": "POST",
        "path": "/api/login",
        "body": {"email": "eve.holt@reqres.in", "password": "cityslicka"},
        "expected_status": 200,
        "assertions": lambda s, d, t: s == 200 and bool(d.get("token"))
    },
    {
        "id": 9,
        "name": "POST - Login Unsuccessful Fault",
        "method": "POST",
        "path": "/api/login",
        "body": {"email": "peter@klaven"},
        "expected_status": 400,
        "assertions": lambda s, d, t: s == 400 and d.get("error") == "Missing password"
    },
    {
        "id": 10,
        "name": "GET - Delayed Response Stress Test",
        "method": "GET",
        "path": "/api/users?delay=3",
        "body": None,
        "expected_status": 200,
        "assertions": lambda s, d, t: s == 200 and t >= 3000 and len(d.get("data", [])) > 0
    }
]

def main():
    print("=" * 70)
    print("Reqres API Automated Testing Suite - Execution Report")
    print("Student: Milind Singhal | UID: 24BCS11065 | Chandigarh University")
    print("=" * 70)
    
    passed_count = 0
    total = len(TEST_CASES)
    
    for tc in TEST_CASES:
        url = BASE_URL + tc["path"]
        data = json.dumps(tc["body"]).encode("utf-8") if tc["body"] else None
        req = urllib.request.Request(url, data=data, headers=HEADERS, method=tc["method"])
        
        start = time.time()
        status = None
        raw_body = ""
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                status = resp.status
                raw_body = resp.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            status = e.code
            raw_body = e.read().decode("utf-8")
        except Exception as e:
            print(f"[ERROR] Request {tc['id']} network failure: {e}")
            continue
            
        elapsed_ms = round((time.time() - start) * 1000, 2)
        try:
            data_json = json.loads(raw_body) if raw_body else {}
        except:
            data_json = {}
            
        test_passed = tc["assertions"](status, data_json, elapsed_ms)
        if test_passed:
            passed_count += 1
            res_str = "PASS"
        else:
            res_str = "FAIL"
            
        print(f"[{res_str}] Request {tc['id']}: {tc['name']}")
        print(f"       {tc['method']} {url} | HTTP {status} | Latency: {elapsed_ms}ms")
        
    print("-" * 70)
    print(f"Summary: {passed_count}/{total} Passed ({(passed_count/total)*100:.1f}%)")
    print("=" * 70)

if __name__ == "__main__":
    main()
