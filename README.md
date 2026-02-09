# CRUD App
A simple CRUD (Create, Read, Update, Delete) application built with **FastAPI** and containerized using **Docker**.  
The backend uses **PostgreSQL** as the database, managed via Docker Compose.

## Features
- Create, read, update, and delete notes
- RESTful API built with FastAPI
- PostgreSQL database containerized with Docker
- Easy setup using Docker Compose

## Project Structure
- `main.py` → FastAPI entry point
- `models.py` → Database models
- `database.py` → Database connection logic
- `Dockerfile` → FastAPI container setup
- `docker-compose.yml` → Orchestration for FastAPI + PostgreSQL
- `requirements.txt` → Python dependencies

## Installation & Setup

### Prerequisites
- Python 3.10+
- Docker & Docker Compose
- Git

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/<YourUsername>/fastapi-notes.git
   cd fastapi-notes
docker-compose up --build
http://localhost:8000/docs

---

### 5. Usage
```markdown
## Usage
- Open Swagger UI at `/docs` to test endpoints.
- Example endpoints:
  - `POST /notes/` → Create a note
  - `GET /notes/` → List all notes
  - `PUT /notes/{id}` → Update a note
  - `DELETE /notes/{id}` → Delete a note

## Future Improvements
- Deploy on AWS EC2
- Add authentication (JWT)
- Add frontend (React/Vue)


