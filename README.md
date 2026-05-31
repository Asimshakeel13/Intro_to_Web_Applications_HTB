# SentinAI-Lab: Two-Tier Web Application & Stored XSS Lab

An interactive, dark-themed local laboratory designed to demonstrate modern web application architecture, asynchronous API data pipelines, and the exploitation and remediation of **Stored Cross-Site Scripting (XSS)** vulnerabilities.

---

## 🛠️ Project Architecture

This project implements a lightweight **Two-Tier Architecture** utilizing a client-side presentation layer and an asynchronous server-side application logic layer.

* **Frontend (Presentation Layer):** Built with HTML5, styled with a modern dark-themed CSS interface, and powered by asynchronous JavaScript (DOM manipulation and the `fetch` API).
* **Backend (Application/API Layer):** Built with Python using the **Flask** micro-framework, serving a structured API endpoint and managing a mock non-relational (NoSQL) JSON-like database array.


[ Client Browser ] 
           │
    (1) HTTP GET Request / User Input ID
           ▼
[ Flask Backend (app.py) ] ──(2) Queries──► [ Mock NoSQL JSON DB ]
│                                         │
(4) DOM Injection via textContent       (3) Returns Record Object
▲                                         │
└───────────────────(JSON Data)───────────┘


---

## 🚀 Lab Milestones & Activity Summary

### 1. Environment & Server Initialization
* Installed and initialized a local Python development environment using Flask.
* Structured a standardized web repository splitting execution logic (`app.py`) from user view templates (`/templates/index.html`).

### 2. UI Engineering & Interactivity
* Designed a custom dashboard leveraging a dark aesthetic palette (`#0d1117`, `#161b22`) mimicking professional offensive security tools.
* Programmed client-side JavaScript event listeners to capture form input strings, sanitize whitespace, and dynamically modify DOM state visibility.

### 3. API Data Pipeline Integration
* Created a secure RESTful API endpoint mapping on `/api/v1/vuln/<user_id>`.
* Integrated a mock non-relational database collection representing network vulnerability scanner signatures.
* Wired the frontend to trigger a non-blocking asynchronous `fetch()` network routine down the local loopback pipeline, mapping incoming server-side JSON streams straight into client data containers.

### 4. Vulnerability Assessment & Exploitation (The Flaw)
* **The Vulnerability:** The frontend dashboard initially utilized the unsafe `.innerHTML` property to render data parameters blindly from the backend pipeline.
* **The Attack Vector:** Poisoned the database store at index node `3` with a malicious HTML/JavaScript string payload: 
  `"<img src=x onerror=alert('SentinAI_Hacked_via_XSS')>"`
* **The Impact:** When queried, the browser parsed the incoming payload as executable layout source code rather than literal text string parameters, successfully executing a client-side **Stored XSS** routine.

### 5. Defensive Remediation & Hardening
* Evaluated the underlying DOM sink flaw. 
* Refactored the asynchronous layout script engine to sever layout structures from raw dataset payloads.
* Applied **Context-Aware Output Encoding** by populating individual elements via **`.textContent`**. This neutralized the script brackets (`<` and `>`), rendering them safely as plain text text values and eliminating the execution vector completely.

---

## 💻 Source Code Repository Structure

### `app.py` (Backend Engine)
```python
