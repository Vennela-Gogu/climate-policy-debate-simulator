# Climate Policy Debate Simulator

## Overview

Climate Policy Debate Simulator is a FastAPI-based web application that simulates a multi-agent climate policy debate using a local Large Language Model (LLM) through Ollama.

The application loads policy documents for the USA, EU, and China, retrieves country-specific policy information, and generates AI-powered debate responses for multiple rounds.

---

## Features

- Multi-agent climate policy debate (USA, EU, China)
- Retrieval-Augmented Generation (RAG) using country policy documents
- FastAPI REST API
- Ollama local LLM integration
- Simple browser-based frontend
- Dockerized deployment using Docker Compose

---

## Project Structure

climate-policy-debate-simulator/
│
├── agents/
│   └── debater.py
├── core/
│   └── rag_service.py
├── data/
│   └── policies/
│       ├── usa_policy.json
│       ├── eu_policy.json
│       └── china_policy.json
├── static/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── tests/
│   └── test_debate.py
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md


---

## Setup Instructions

### 1. Clone the Repository

git clone https://github.com/Vennela-Gogu/climate-policy-debate-simulator.git

cd climate-policy-debate-simulator

---

### 2. Configure Environment

Create a `.env` file from `.env.example`.

Example:

OLLAMA_BASE_URL=http://ollama:11434
LLM_MODEL_NAME=mistral

---

### 3. Start the Application

docker-compose up --build -d

---

### 4. Download the LLM (First Run Only)

docker exec -it ollama ollama pull mistral

The downloaded model is stored inside the mounted `ollama_data` volume and does not need to be downloaded again unless the volume is deleted.

---

### 5. Access the Application

Frontend

http://localhost:8000

Swagger API

http://localhost:8000/docs

Health Check

http://localhost:8000/health

---

## API Endpoints

### GET /health

Returns application health status.

Example Response

{
  "status": "healthy"
}

---

### GET /policies/{country_code}

Returns the policy document for a specific country.

Example

GET /policies/usa
GET /policies/eu
GET /policies/china

---

### POST /debate/start

Starts a multi-agent climate policy debate.

Example Request

{
  "topic": "Solar Energy",
  "rounds": 2
}

Example Response

{
  "topic": "Solar Energy",
  "rounds": 2,
  "transcript": [
    {
      "round": 1,
      "agent": "USA",
      "stance": "supportive",
      "message": "...",
      "timestamp": "2026-05-29T16:46:42.970610"
    }
  ]
}

---

## Frontend Usage

1. Open the application in your browser.
2. Enter a debate topic.
3. Enter the number of rounds.
4. Click **Start Debate**.
5. View the generated debate transcript for USA, EU, and China.

---

## Technologies Used

- Python 3.11
- FastAPI
- Ollama
- Docker & Docker Compose
- HTML
- CSS
- JavaScript

---

## Sample Debate Topics

- Solar Energy
- Renewable Energy
- Carbon Tax
- Electric Vehicles
- Climate Neutrality
- Green Infrastructure