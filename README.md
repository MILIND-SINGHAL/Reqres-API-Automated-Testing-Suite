# Reqres API Automated Testing Suite & Academic Project Report

**Author:** Milind Singhal  
**UID:** 24BCS11065  
**Institution:** Chandigarh University  
**Target SUT (System Under Test):** [Reqres.in](https://reqres.in) Public REST API  

---

## 📌 Project Overview

This repository hosts the complete academic submission and automated testing artifacts for the **Automated API Testing Suite using Postman, Newman, and Chai.js BDD Assertions**. The test suite validates 10 distinct API interactions across standard CRUD operations, schema validation, state persistence, error boundaries, and network latency thresholds.

---

## 📂 Repository Contents

| File Name | Description | Status |
| :--- | :--- | :--- |
| `My Collection.postman_collection.json` | Original Postman Collection v2.1.0 with embedded `baseUrl` variable & test scripts | Verified & Working |
| `Reqres_API_Automated_Testing_Suite.postman_collection.json` | Formally named alias for CI/CD pipelines and evaluator review | Verified & Working |
| `Final_Project_Report_10_Requests_Numbered.docx` | Comprehensive 7,700+ word academic project report with certificate, architecture, Chai.js test code, and empirical latency tables | Validated OpenXML Document |
| `test_runner.py` | Standalone Python validation harness executing all 10 requests against the live API | 10/10 Passed (100%) |

---

## 🧪 Test Suite Specification (10 Numbered Requests)

| # | Request Name | HTTP Method | Endpoint | Expected Status | Primary Validations / Assertions |
| :-: | :--- | :---: | :--- | :---: | :--- |
| **1** | Paginated User Directory | `GET` | `/api/users?page=2` | `200 OK` | `status == 200`, latency < 1000ms, `page == 2`, records > 0 |
| **2** | User Creation & Payload Validation | `POST` | `/api/users` | `201 Created` | `name == "Milind Singhal"`, `job == "Data Engineer"`, persists `createdUserId` |
| **3** | Full Resource Modification | `PUT` | `/api/users/2` | `200 OK` | `job == "Lead Platform Engineer"`, `updatedAt` timestamp present |
| **4** | Resource Termination | `DELETE` | `/api/users/2` | `204 No Content` | HTTP 204 confirmation with empty response body |
| **5** | Negative Registration Fault | `POST` | `/api/register` | `400 Bad Request` | Missing password payload generates `"Missing password"` error |
| **6** | Single User Not Found Boundary | `GET` | `/api/users/23` | `404 Not Found` | HTTP 404 status, empty JSON object boundary |
| **7** | Partial Resource Update | `PATCH` | `/api/users/2` | `200 OK` | `job == "Principal Cloud Architect"`, `updatedAt` present |
| **8** | Login Successful & Token Persistence | `POST` | `/api/login` | `200 OK` | Auth token generated (`QpwL5tke4Pnpja7X4`) and saved to `authToken` variable |
| **9** | Login Unsuccessful Fault | `POST` | `/api/login` | `400 Bad Request` | Validates error boundary `"Missing password"` |
| **10** | Delayed Response Stress Test | `GET` | `/api/users?delay=3` | `200 OK` | Latency exceeds 3000ms simulated network delay, schema integrity intact |

---

## 🚀 How to Run the Tests

### Option A: Using Postman GUI
1. Open **Postman**.
2. Click **Import** (top left) and select `My Collection.postman_collection.json`.
3. The collection is pre-configured with `baseUrl = https://reqres.in`.
4. Click **Run Collection** to execute all 10 tests sequentially.

### Option B: Using Newman (CLI / CI/CD)
```bash
npx newman run "My Collection.postman_collection.json" --reporters cli
```

### Option C: Using Standalone Python Runner
```bash
python test_runner.py
```

---

## 📊 Live Verification Results

```
======================================================================
Reqres API Automated Testing Suite - Execution Report
Student: Milind Singhal | UID: 24BCS11065 | Chandigarh University
======================================================================
[PASS] Request 1: GET - Paginated User Directory
       GET https://reqres.in/api/users?page=2 | HTTP 200 | Latency: 338.56ms
[PASS] Request 2: POST - User Creation and Payload Validation
       POST https://reqres.in/api/users | HTTP 201 | Latency: 366.89ms
[PASS] Request 3: PUT - Full Resource Modification
       PUT https://reqres.in/api/users/2 | HTTP 200 | Latency: 397.47ms
[PASS] Request 4: DELETE - Resource Termination
       DELETE https://reqres.in/api/users/2 | HTTP 204 | Latency: 206.14ms
[PASS] Request 5: POST - Negative Registration Fault
       POST https://reqres.in/api/register | HTTP 400 | Latency: 352.47ms
[PASS] Request 6: GET - Single User Not Found Boundary
       GET https://reqres.in/api/users/23 | HTTP 404 | Latency: 368.68ms
[PASS] Request 7: PATCH - Partial Resource Update
       PATCH https://reqres.in/api/users/2 | HTTP 200 | Latency: 258.32ms
[PASS] Request 8: POST - Login Successful & Token Persistence
       POST https://reqres.in/api/login | HTTP 200 | Latency: 248.52ms
[PASS] Request 9: POST - Login Unsuccessful Fault
       POST https://reqres.in/api/login | HTTP 400 | Latency: 203.72ms
[PASS] Request 10: GET - Delayed Response Stress Test
       GET https://reqres.in/api/users?delay=3 | HTTP 200 | Latency: 3243.84ms
----------------------------------------------------------------------
Summary: 10/10 Passed (100.0%)
======================================================================
```
