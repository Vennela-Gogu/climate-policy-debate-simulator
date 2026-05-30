# Climate Policy Debate Simulator

## Overview

Climate Policy Debate Simulator is a FastAPI-based application that simulates climate policy debates using a Large Language Model (LLM) powered by Ollama. The system uses a simple Retrieval-Augmented Generation (RAG) approach to retrieve relevant climate policy documents and generate debate arguments based on the selected topic.

The application includes:

* FastAPI backend
* Ollama LLM integration
* Policy document retrieval (RAG)
* Multi-round debate simulation
* Simple web-based frontend
* Dockerized deployment

---

## Features

* Retrieve relevant climate policy documents based on a debate topic
* Generate AI-powered climate policy arguments
* Simulate multiple debate rounds with alternating support and oppose positions
* REST API endpoints for policy retrieval and debate generation
* Simple browser-based user interface
* Fully containerized using Docker Compose

---

## Project Structure


climate-policy-debate-simulator/
│
├── agents/
│   └── debater.py
│
├── core/
│   └── rag_service.py
│
├── data/
│   └── policies/
│       ├── usa_policy.json
│       ├── china_policy.json
│       └── eu_policy.json
│
├── static/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
|__tests
|    |--test_debater.py
|    
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example


---

## Setup Instructions

### 1. Clone the Repository


git clone https://github.com/Vennela-Gogu/climate-policy-debate-simulator.git
cd climate-policy-debate-simulator

### 2. Start Services


docker-compose up --build -d


### 3. Pull Ollama Model


If the model is not already available:


docker exec -it ollama ollama pull llama3

This step is required only on the first run. The model is persisted in the ollama_data volume and does not need to be downloaded again unless the volume is removed.


### 4. Verify Services

Health Check:


http://localhost:8000/health


Swagger Documentation:


http://localhost:8000/docs


Frontend:


http://localhost:8000


---

## API Endpoints

### GET /health

Returns application health status.

Example Response:


{
  "status": "healthy"
}


---

### GET /policies

Retrieve policies relevant to a topic.

Example:


GET /policies?topic=solar


---

### POST /debate

Generate a multi-round debate.

Request:


{
  "topic": "solar",
  "rounds": 3
}


Response:


{
  "topic": "solar",
  "rounds": 3,
  "transcript": [...]
}


---

## Frontend Usage

1. Open:


http://localhost:8000


2. Enter a debate topic.
3. Select the number of debate rounds.
4. Click **Start Debate**.
5. Review the generated debate transcript.

---

## Technologies Used

* Python 3.11
* FastAPI
* Ollama
* Docker
* HTML
* CSS
* JavaScript

---

## Sample Topics

* Solar Energy
* Renewable Energy
* Carbon Tax
* Climate Neutrality
* Green Infrastructure

---

