Backend Developer Technical Assessment
📌 Overview

This project implements a Dockerized backend data pipeline consisting of three services:

Flask Mock Server – Serves customer data from a JSON file

FastAPI Pipeline Service – Ingests data from Flask and stores it in PostgreSQL

PostgreSQL – Persistent data storage

Data Flow:
Flask API (JSON) → FastAPI Ingestion → PostgreSQL → API Responses

🛠 Tech Stack

Python 3.10+
Flask
FastAPI
SQLAlchemy
PostgreSQL 15
Docker & Docker Compose

📂 Project Structure
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/
│   │   └── customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/
    │   └── customer.py
    ├── services/
    │   └── ingestion.py
    ├── Dockerfile
    └── requirements.txt

⚙️ Prerequisites

Ensure the following are installed and running:

Docker Desktop

Python 3.10+

Git

Verify Docker installation:

docker --version
docker-compose --version

🚀 Setup & Run the Application
1️⃣ Clone the Repository
git clone https://github.com/satvika-renukunta/backend-assessment.git
cd backend-assessment

2️⃣ Start All Services
docker-compose up -d --build


This will start:

Flask Mock Server → http://localhost:5000

FastAPI Pipeline → http://localhost:8000

🔌 API Endpoints
🔹 Flask Mock Server (Port 5000)
Get Customers (Paginated)
GET /api/customers?page=1&limit=5

Get Customer by ID
GET /api/customers/{customer_id}

Health Check
GET /api/health


Response Format

{
  "data": [...],
  "total": 22,
  "page": 1,
  "limit": 5
}

🔹 FastAPI Pipeline Service (Port 8000)
Ingest Data from Flask → PostgreSQL
curl -X POST http://localhost:8000/api/ingest


Response

{
  "status": "success",
  "records_processed": 22
}

Get Customers from Database (Paginated)
curl http://localhost:8000/api/customers?page=1&limit=5

Get Customer by ID
curl http://localhost:8000/api/customers/CUST001


Returns 404 if customer not found.

🗄 Database Schema

Table: customers

Column	Type
customer_id	VARCHAR(50) (PK)
first_name	VARCHAR(100)
last_name	VARCHAR(100)
email	VARCHAR(255)
phone	VARCHAR(20)
address	TEXT
date_of_birth	DATE
account_balance	DECIMAL(15,2)
created_at	TIMESTAMP