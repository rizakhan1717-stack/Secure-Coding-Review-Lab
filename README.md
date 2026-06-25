# Secure Coding Review Lab

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Security](https://img.shields.io/badge/Security-Code%20Review-orange) ![Status](https://img.shields.io/badge/Status-Completed-success)

## Project Overview

This project is a **secure coding review** completed for the Cybersecurity Portfolio Project. It reviews a deliberately vulnerable Python web application, identifies common security weaknesses, and provides a corrected secure version of the application.

The project demonstrates both manual security review and static analysis using Bandit. It focuses on secure development principles that are relevant to real software engineering and application security work.

## Security Issues Reviewed

- Hardcoded secrets
- Debug mode enabled in production
- Weak input validation
- Poor authentication logic
- Insecure error handling
- SQL injection-style risky patterns
- Missing security headers
- Lack of secure coding practices

## Included Work

- Vulnerable Python application
- Secure/remediated Python application
- Static analysis configuration
- Security review report
- Secure coding checklist
- Video explanation script

## Folder Structure

```text
secure-coding-review-lab/
├── README.md
├── requirements.txt
├── bandit.yaml
├── vulnerable_app/
│  └── app.py
├── secure_app/
│  └── app.py
└── docs/
  ├── Security_Review_Report.md
  ├── Secure_Coding_Checklist.md
  └── VIDEO_SCRIPT.md
```

## Installation

```bash
git clone https://github.com/your-username/secure-coding-review-lab.git
cd secure-coding-review-lab
pip install -r requirements.txt
```

## Run the Vulnerable Version

```bash
python vulnerable_app/app.py
```

## Run the Secure Version

```bash
python secure_app/app.py
```

## Run Static Analysis

```bash
bandit -r vulnerable_app -c bandit.yaml
bandit -r secure_app -c bandit.yaml
```

## Main Findings Summary

| Area | Risk | Recommendation |
|---|---|---|
| Hardcoded secrets | High | Use environment variables or a secret manager |
| Debug mode | High | Disable debug mode outside development |
| Input handling | Medium | Validate and sanitize all user input |
| Error handling | Medium | Avoid exposing internal details |
| Security headers | Medium | Add secure HTTP headers |

## Project Scope Mapping

This project satisfies Task 3 requirements by:

- Selecting Python as the reviewed language
- Auditing a vulnerable application
- Using manual inspection and Bandit static analysis
- Documenting vulnerabilities and remediation steps
- Providing secure coding recommendations

## Author

Riza Khan 
Cybersecurity Portfolio Project