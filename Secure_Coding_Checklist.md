# Secure Coding Checklist

## Input Validation

- Validate type, length, format, and allowed characters
- Reject unexpected input early
- Use allowlists instead of blocklists where possible

## Authentication

- Hash passwords using approved libraries
- Do not store plaintext passwords
- Avoid default credentials
- Rate limit login attempts in production

## Database Security

- Use parameterized queries
- Avoid dynamic SQL from user input
- Use least-privilege database accounts

## Secrets Management

- Never hardcode API keys, passwords, or session secrets
- Use environment variables or secret managers
- Rotate secrets if exposed

## Web Security

- Escape output
- Add Content Security Policy
- Use HttpOnly and SameSite cookies
- Use HTTPS in production
- Disable debug mode

## Logging

- Log security events
- Do not log passwords, tokens, or OTPs
- Protect log files from unauthorized access
