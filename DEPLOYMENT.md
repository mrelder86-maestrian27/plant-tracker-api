# Deployment Guide
- **Live Base URL:** https://plant-tracker-api-ewyj.onrender.com
- **Health Check:** GET /simple/health
## Quick Verification Commands
### Health Check
curl -i https://plant-tracker-api-ewyj.onrender.com/simple/health
### Register & Login
curl -i -X POST [https://plant-tracker-api-ewyj.onrender.com/auth/register](https://plant-tracker-api-ewyj.onrender.com/auth/register) \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "YourPassword123!"}'
curl -i -X POST [https://plant-tracker-api-ewyj.onrender.com/auth/login](https://plant-tracker-api-ewyj.onrender.com/auth/login) \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "YourPassword123!"}'
### Create a Plant (Authenticated)
curl -i -X POST [https://plant-tracker-api-ewyj.onrender.com/plants](https://plant-tracker-api-ewyj.onrender.com/plants) \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <YOUR_JWT>" \
  -d '{"name": "Peace Lily", "species": "Spathiphyllum"}'
