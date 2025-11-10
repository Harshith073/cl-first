# Security Policy

## Supported Versions

We release patches for security vulnerabilities. Which versions are eligible for receiving such patches depends on the CVSS v3.0 Rating:

| Version | Supported          |
| ------- | ------------------ |
| 2.x.x   | :white_check_mark: |
| 1.x.x   | :x:                |

## Reporting a Vulnerability

We take the security of Smart Budgeting App seriously. If you believe you have found a security vulnerability, please report it to us as described below.

### Where to Report

**Please do NOT report security vulnerabilities through public GitHub issues.**

Instead, please report them via email to: security@example.com

You should receive a response within 48 hours. If for some reason you do not, please follow up via email to ensure we received your original message.

### What to Include

Please include the following information in your report:

- Type of issue (e.g., buffer overflow, SQL injection, cross-site scripting, etc.)
- Full paths of source file(s) related to the manifestation of the issue
- The location of the affected source code (tag/branch/commit or direct URL)
- Any special configuration required to reproduce the issue
- Step-by-step instructions to reproduce the issue
- Proof-of-concept or exploit code (if possible)
- Impact of the issue, including how an attacker might exploit the issue

### Preferred Languages

We prefer all communications to be in English.

## Security Measures

### Authentication & Authorization
- JWT-based authentication with secure token rotation
- Password hashing using bcrypt with configurable work factor
- Role-based access control (RBAC)
- Session management with automatic timeout

### Data Protection
- HTTPS/TLS encryption for all communications
- Sensitive data encryption at rest
- SQL injection prevention through parameterized queries
- XSS protection through input sanitization and CSP headers

### API Security
- Rate limiting on all endpoints
- CORS configuration for allowed origins
- Request validation and sanitization
- API versioning for backward compatibility

### Infrastructure
- Docker container security with non-root users
- Regular dependency updates and vulnerability scanning
- Automated security testing in CI/CD pipeline
- Secret management through environment variables

### Monitoring & Logging
- Comprehensive security event logging
- Real-time alerting for suspicious activities
- Audit trails for all sensitive operations
- GDPR-compliant data handling

## Security Best Practices for Users

1. **Strong Passwords**: Use passwords with at least 12 characters including uppercase, lowercase, numbers, and special characters
2. **Environment Variables**: Never commit `.env` files or secrets to version control
3. **Updates**: Keep your installation up to date with the latest security patches
4. **HTTPS**: Always use HTTPS in production environments
5. **Backups**: Regularly backup your data
6. **Access Control**: Limit administrative access to trusted users only

## Compliance

This application follows security best practices including:
- OWASP Top 10 mitigation strategies
- GDPR data protection requirements
- SOC 2 security standards
- PCI DSS guidelines for payment data (if applicable)

## Security Updates

Security updates will be released as soon as possible after a vulnerability is confirmed. Check the [CHANGELOG](CHANGELOG.md) for security-related updates.

## Hall of Fame

We appreciate the security research community. Security researchers who responsibly disclose vulnerabilities will be acknowledged in our Hall of Fame (with their permission).

---

Last updated: 2025-01-10
