
# Full CRUD & RBAC Verification Transcript

## 1. Create (`POST /plants`)
- Authenticated owner (`201 Created`): `curl -i -X POST -H "Authorization: Bearer <user-token>" -H "Content-Type: application/json" -d '{"name": "Peace Lily", "species": "Spathiphyllum", "watering_schedule": "Weekly", "notes": "Keep out of direct sun"}' http://127.0.0.1:5000/plants`
- Unauthenticated (`401 Unauthorized`): `{"error": "Unauthorized"}`
- Invalid payload (`400 Bad Request`): `{"error": "name is required"}`

## 2. Read & List (`GET /plants`, `GET /plants/<id>`)
- Authenticated list (`200 OK`): Paginated response scoped to current user (`page`, `pages`, `per_page`, `total`)
- Owner read `/plants/8` (`200 OK`): Returned Peace Lily (`id: 8`, `user_id: 10`)
- Non-existent `/plants/99999` (`404 Not Found`): `{"error": "Plant not found"}`

## 3. Update (`PATCH /plants/8`)
- Authenticated owner (`200 OK`): Updated `notes` to `"Water twice a week"`
- Unauthenticated (`401 Unauthorized`): `{"error": "Unauthorized"}`
- Non-owner user (`404 Not Found`): `{"error": "Plant not found"}`

## 4. Delete (`DELETE /plants/8`)
- Authenticated owner (`200 OK`): `{"message": "Plant deleted"}`
- Follow-up `GET /plants/8` (`404 Not Found`): `{"error": "Plant not found"}`

## 5. Admin Role Check (`GET /simple/admin/ping`)
- Admin token (`200 OK`): `{"message": "admin ok"}`
- Normal user token (`403 Forbidden`): `{"error": "Forbidden"}`
