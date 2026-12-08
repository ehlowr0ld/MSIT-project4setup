from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI(title="Project 4")


class AnswerRequest(BaseModel):
    question: str


@app.get("/health")
def health(response: Response):
    health_payload = {"status": "ok"}
    response.status_code = (
        status.HTTP_200_OK
        if health_payload.get("status") == "ok"
        else status.HTTP_503_SERVICE_UNAVAILABLE
    )
    return health_payload


@app.post("/v1/answer")
def answer(payload: AnswerRequest, response: Response):
    response.status_code = status.HTTP_200_OK
    return {"answer": f"Stub response to: {payload.question}"}
