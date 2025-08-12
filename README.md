# FastAPI JWT Authentication with Refresh Token Rotation

## Overview
This project demonstrates secure authentication in FastAPI using JWTs, refresh tokens, and refresh token rotation. It uses SQLAlchemy ORM and PostgreSQL (via Docker).

## Features
- User registration and login
- JWT access and refresh tokens
- Refresh token rotation (secure, single-use)
- Tokens stored in HTTP-only cookies
- SQLAlchemy ORM for database operations
- PostgreSQL database via Docker

## Project Structure
```
├── main.py
├── route/
│   └── routes.py
├── controller/
│   └── auth_controller.py
├── schemas/
│   ├── models.py
│   └── user.py
├── services/
│   └── user_service.py
├── utilites/
│   ├── database.py
│   ├── jwt.py
│   └── security.py
├── requirements.txt
├── docker-compose.yml
├── .env
```

## Setup
1. **Clone the repository**
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Start PostgreSQL with Docker**
   ```bash
   docker-compose up -d
   ```
4. **Configure environment variables**
   Edit `.env` as needed (default values provided).
5. **Run FastAPI app**
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints
- `POST /register` — Register a new user
- `POST /login` — Login and receive tokens
- `POST /refresh` — Rotate refresh token and get new access/refresh tokens

## Security Notes
- Refresh tokens are stored in the database for rotation and revocation.
- Tokens are sent in HTTP-only cookies for security.
- Passwords are hashed using bcrypt.

## Database Tables
- `users` — Stores user credentials
- `refresh_tokens` — Stores current valid refresh tokens for each user

## License
MIT
