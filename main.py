from fastapi import FastAPI
from pydantic import BaseModel
from agents.debater import generate_argument

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from core.rag_service import load_country_policy
from datetime import datetime

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


class DebateRequest(BaseModel):
    topic: str
    rounds: int


@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/policies/{country_code}")
def get_policy(country_code: str):

    return load_country_policy(country_code)


@app.post("/debate/start")
def start_debate(request: DebateRequest):

    transcript = []

    agents = [
        "USA",
        "EU",
        "China"
    ]
    stances = {
        "USA": "supportive",
        "EU": "neutral",
        "China": "opposed"
    }

    for round_num in range(1, request.rounds + 1):

        for agent in agents:

            context_docs = load_country_policy(agent.lower())

            print(f"Generating for {agent}...")

            message = generate_argument(
                topic=request.topic,
                country=agent,
                stance=stances[agent],
                context_docs=context_docs
            )
            print("Argument generated")
            

            transcript.append({

                "round": round_num,

                "agent": agent,

                "stance": stances[agent],

                "message": message,

                "timestamp": datetime.utcnow().isoformat()

            })

    return {

        "topic": request.topic,

        "rounds": request.rounds,

        "transcript": transcript

    }