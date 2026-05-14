# EHES_QUICKTARGET

## Project Overview

EHES_QUICKTARGET is a lightweight simulation of a **Head-End System (HES)** backend built using FastAPI.

The system allows:

* Creating command requests for meters
* Retrieving command data using filters
* Secure access using JWT-based authentication
* Database interaction using PostgreSQL

This project follows a clean **layered architecture**:

* API Layer (Routes)
* Service Layer (Business logic)
* Repository Layer (DB interaction)
* Models & Schemas

---

## Tech Stack

* FastAPI (API framework)
* SQLAlchemy (ORM)
* PostgreSQL (Database)
* JWT (Authentication)
* Passlib + bcrypt (Password hashing)

---

## Features

* Create HES command requests
* Fetch command data with filters
* JWT-based authentication (login once, use token)
* Swagger UI for API testing
* Structured and scalable project architecture

---

## Quick Start Guide

### 1. Start PostgreSQL

Ensure PostgreSQL service is running:

```id="x3b0sj"
Win + R → services.msc
```

---

### 2. Open Project

```id="s1qk2p"
cd C:\Users\dheer\Projects\EHES_QUICKTARGET
```

---

### 3. Activate Virtual Environment

```id="2o6q0r"
venv\Scripts\activate
```

---

### 4. Check `.env`

Ensure database URL is correct:

```id="c0b5f4"
DATABASE_URL=postgresql://postgres:Dry%406691@localhost:5432/quick_db
```

---

### 5. Install Dependencies

```id="f0lqk7"
pip install -r requirements.txt
```

---

### 6. Run Server

```id="qv2rm5"
python -m uvicorn app.main:app --reload
```

---

### 7. Open Swagger UI

```id="t9r2lw"
http://127.0.0.1:8000/docs
```

---

## Authentication Flow

1. Call `/token` API with username & password
2. Copy the `access_token`
3. Click **Authorize** in Swagger
4. Paste the token
5. Access secured APIs

---

## API Categories

* **Auth**

  * POST `/token`

* **Commands**

  * POST `/api/HES/RequestOnDemandData`
  * GET `/api/HES/RequestOnDemandData`

---

## Notes

* No need to restart PostgreSQL every time
* No need to open SQL shell regularly
* Just ensure DB is running and start the server

---

## Future Enhancements

* Validation (command_type restrictions)
* Duplicate request handling
* Profile APIs (IP, BP, BLP)
* Role-based authentication
* Logging & monitoring

---
Why .md (Markdown)?
Markdown is a lightweight formatting language that allows you to write structured content easily.
README.md = Project documentation file
.md = formatted, readable, structured