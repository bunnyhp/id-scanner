# API Documentation

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Most endpoints require authentication using JWT tokens. Include the token in the Authorization header:

```
Authorization: Bearer <your-token>
```

## Endpoints

### Authentication

#### Register User
```
POST /auth/register
```

Request body:
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "full_name": "string (optional)",
  "is_superuser": false
}
```

#### Login
```
POST /auth/login
```

Request (form data):
```
username: string
password: string
```

Response:
```json
{
  "access_token": "string",
  "token_type": "bearer"
}
```

#### Get Current User
```
GET /auth/me
```

Requires authentication.

### ID Scanning

#### Upload and Scan ID
```
POST /scan/upload
```

Request (multipart/form-data):
- `file`: Image file (jpg, png, pdf)
- `scan_type`: string (default: "check_in")
- `notes`: string (optional)

Response:
```json
{
  "id": 1,
  "guest_id": 1,
  "scan_type": "check_in",
  "image_path": "uploads/id_scans/...",
  "ocr_data": {
    "name": "John Doe",
    "id_number": "ABC123456",
    "date_of_birth": "01/01/1990",
    "nationality": "US",
    "confidence": 0.95
  },
  "verification_status": "approved",
  "verification_score": 0.95,
  "is_valid_document": true,
  "security_flags": [],
  "created_at": "2024-01-01T00:00:00"
}
```

#### Get Scan Details
```
GET /scan/{scan_id}
```

#### List Guests
```
GET /guests?skip=0&limit=100
```

#### Get Guest Details
```
GET /guests/{guest_id}
```

### Blacklist Management

#### Add to Blacklist
```
POST /blacklist
```

Request body:
```json
{
  "guest_id": 1,
  "reason": "Security concern",
  "source": "manual",
  "severity": "medium",
  "is_active": true
}
```

#### Remove from Blacklist
```
DELETE /blacklist/{guest_id}
```

#### List Blacklist Entries
```
GET /blacklist?skip=0&limit=100&active_only=true
```

#### Get Blacklist Entry
```
GET /blacklist/{entry_id}
```

### Security

#### Get Security Events
```
GET /security/events?limit=50&event_type=&severity=
```

### Admin

#### Get Statistics
```
GET /admin/stats
```

Requires superuser privileges.

Response:
```json
{
  "total_guests": 100,
  "blacklisted_guests": 5,
  "total_scans": 500,
  "approved_scans": 450,
  "rejected_scans": 50,
  "total_security_events": 1000
}
```

#### Get Security Events (Admin)
```
GET /admin/security-events?skip=0&limit=100&severity=
```

Requires superuser privileges.

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message"
}
```

Common status codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `500`: Internal Server Error

## Interactive API Documentation

When the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

