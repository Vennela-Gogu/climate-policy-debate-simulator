from fastapi import FastAPI
from pydantic import BaseModel

from core.rag_service import retrieve_relevant_policies
from agents.debater import generate_argument

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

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


@app.get("/policies")
def get_policies(topic: str):
    policies = retrieve_relevant_policies(topic)

    return {
        "topic": topic,
        "matched_policies": policies
    }


@app.post("/debate")
def debate(request: DebateRequest):

    context_docs = retrieve_relevant_policies(request.topic)

    transcript = []

    for round_num in range(1, request.rounds + 1):

        stance = "support" if round_num % 2 != 0 else "oppose"

        argument = generate_argument(
            topic=request.topic,
            stance=stance,
            context_docs=context_docs
        )

        transcript.append({
            "round": round_num,
            "stance": stance,
            "argument": argument
        })

    return {
        "topic": request.topic,
        "rounds": request.rounds,
        "transcript": transcript
    }