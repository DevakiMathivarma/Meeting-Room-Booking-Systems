# Meeting Room Booking System

A FastAPI-based Meeting Room Booking System with JWT Authentication, Role-Based Authorization, Room Management, Booking Management, Participant Management, Search, Filtering, Pagination, and Database Persistence.

---

# Features

## Authentication

- JWT Authentication
- User Registration
- User Login
- Password Hashing using bcrypt
- Role-Based Access Control (Admin & Employee)

---

## Meeting Room Management

- Create Room
- View All Rooms
- View Room by ID
- Update Room
- Soft Delete Room

---

## Booking Management

- Create Booking
- View Bookings
- View Booking by ID
- Update Booking
- Cancel Booking
- Prevent Overlapping Bookings
- Validate Booking Time

---

## Participant Management

- Add Participants
- View Participants
- Update Participants
- Delete Participants

---

## Search & Filters

- Filter Bookings by Date
- Filter Bookings by Room
- Search by Meeting Title
- Pagination Support

---

## Security

- JWT Authentication
- Admin Authorization
- Employee Authorization
- Employees can manage only their own bookings
- Admin can manage all rooms and bookings

---

# Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Passlib (bcrypt)
- Python-Jose
- Uvicorn

---

# Project Structure

```text
app/
│
├── auth/
│   └── auth.py
│
├── models/
│   └── models.py
│
├── routes/
│   ├── auth.py
│   ├── room.py
│   ├── booking.py
│   └── participant.py
│
├── schemas/
│   ├── auth_schema.py
│   ├── room_schema.py
│   ├── booking_schema.py
│   └── participant_schema.py
│
├── services/
│   ├── auth_service.py
│   ├── room_service.py
│   ├── booking_service.py
│   └── participant_service.py
│
├── utils/
│   └── auth.py
│
├── database.py
└── main.py
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>
```

```bash
cd Meeting_Room_Booking_System
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=sqlite:///./meeting_room.db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# Run the Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Default Admin

A default admin account is automatically created when the application starts (if it does not already exist).

Email

```
admin@gmail.com
```

Password

```
admin123
```

---

# API Endpoints

## Authentication

| Method | Endpoint |
|---------|----------|
| POST | /auth/register |
| POST | /auth/login |

---

## Meeting Rooms

| Method | Endpoint |
|---------|----------|
| POST | /rooms |
| GET | /rooms |
| GET | /rooms/{room_id} |
| PUT | /rooms/{room_id} |
| DELETE | /rooms/{room_id} |

---

## Bookings

| Method | Endpoint |
|---------|----------|
| POST | /bookings |
| GET | /bookings |
| GET | /bookings/{booking_id} |
| PUT | /bookings/{booking_id} |
| DELETE | /bookings/{booking_id} |

---

## Participants

| Method | Endpoint |
|---------|----------|
| POST | /participants |
| GET | /participants/booking/{booking_id} |
| PUT | /participants/{participant_id} |
| DELETE | /participants/{participant_id} |

---

# Business Rules

- Only Admin can manage meeting rooms.
- Employees can register and log in.
- Employees can create, update, view, and cancel only their own bookings.
- Admin can manage all bookings.
- Room names must be unique.
- Soft delete is used for meeting rooms.
- Booking time must be valid.
- Overlapping bookings for the same room are not allowed.
- Duplicate participant email is not allowed within the same booking.
- Completed bookings cannot be modified.
- Cancelled bookings cannot accept new participants.

---

# Validation

- Required fields validation
- Email validation
- Password hashing
- Booking date validation
- Start time must be earlier than end time
- Duplicate room validation
- Duplicate participant validation
- JWT Token validation
- Role-Based Authorization

---

# Authentication

Use the JWT access token returned from the login API.

Authorization Header

```
Bearer <access_token>
```

