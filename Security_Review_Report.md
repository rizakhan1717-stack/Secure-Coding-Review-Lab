# Secure Coding Review Report

## Application Reviewed

A Python Flask login application was reviewed manually and with static analysis guidance. The vulnerable version intentionally contains common issues that appear in real web applications.

## Executive Summary

The original application contains high-risk vulnerabilities including SQL injection, plaintext password storage, hardcoded secrets, reflected XSS risk, debug mode exposure, and missing security headers. The remediated version uses parameterized queries, password hashing, input validation, safer session settings, and security response headers.

## Findings

| ID | Vulnerability | Severity | Impact | Remediation |
|---|---|---:|---|---|
| F-01 | SQL injection | High | Attackers can bypass login or extract data | Use parameterized queries |
| F-02 | Plaintext password storage | High | Passwords are exposed if DB leaks | Store salted password hashes |
| F-03 | Hardcoded secret key | Medium | Session cookies can be forged if key leaks | Use environment variable or generated secret |
| F-04 | Debug mode enabled | Medium | Stack traces may reveal sensitive data | Disable debug mode in production |
| F-05 | Reflected XSS risk | Medium | User input can execute in browser | Use escaped template variables |
| F-06 | Missing input validation | Medium | Malformed input increases attack surface | Validate length and format |
| F-07 | Missing security headers | Low/Medium | Browser protections are weaker | Add CSP, X-Frame-Options, nosniff |
| F-08 | Weak session configuration | Medium | Session theft risk increases | Set HttpOnly, SameSite, Secure cookies |

## Evidence Examples

### SQL Injection

The vulnerable app builds SQL queries using string formatting:

```python
query = f"SELECT username, role FROM users WHERE username='{username}' AND password='{password}'"
```

A safer version uses parameterized queries:

```python
cur.execute("SELECT username, password_hash, role FROM users WHERE username=?", (username,))
```

### Password Storage

The vulnerable version stores passwords directly. The secure version uses Werkzeug password hashing:

```python
generate_password_hash("ChangeMe-Admin-2026!")
check_password_hash(user[1], password)
```

## Secure Coding Principles Applied

- Validate input before processing
- Escape output in templates
- Never concatenate user input into SQL
- Store passwords using modern hashing
- Keep secrets outside source code
- Disable debug mode in production
- Add browser security headers
- Configure secure session cookies

## Conclusion

The secure version significantly reduces risk by applying basic secure coding controls. This review demonstrates how small coding decisions can create or reduce serious security weaknesses.
