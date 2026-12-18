# Security Policy

## Supported Versions

We actively support the following versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

1. **Do NOT** create a public GitHub issue
2. Email security concerns to: [Your Email]
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

We will respond within 48 hours and work with you to address the issue.

## Security Best Practices

### For Users

1. **Change Default Credentials**: Always change default admin password
2. **Use Strong Secrets**: Generate strong SECRET_KEY and ENCRYPTION_KEY
3. **Enable HTTPS**: Use SSL/TLS in production
4. **Regular Updates**: Keep dependencies updated
5. **Access Control**: Limit admin user creation
6. **Network Security**: Restrict API access to trusted networks
7. **Data Encryption**: Ensure sensitive data is encrypted at rest
8. **Audit Logging**: Regularly review security events

### For Developers

1. **Input Validation**: Always validate and sanitize user input
2. **SQL Injection**: Use parameterized queries (SQLAlchemy handles this)
3. **XSS Prevention**: Sanitize output in frontend
4. **CSRF Protection**: Implement CSRF tokens for state-changing operations
5. **Rate Limiting**: Consider implementing rate limiting for API endpoints
6. **Dependency Scanning**: Regularly scan dependencies for vulnerabilities

## Known Security Considerations

- Default admin credentials must be changed immediately
- CORS is currently set to allow all origins (configure for production)
- File uploads are validated but additional checks may be needed
- Encryption keys should be rotated periodically
- Database backups should be encrypted

## Compliance

This system handles sensitive personal information. Ensure compliance with:
- GDPR (if applicable)
- Local data protection regulations
- Hotel industry security standards

