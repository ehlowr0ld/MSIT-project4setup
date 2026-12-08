#!/bin/env python

from fastapi import FastAPI
from fastapi import Response, status

app = FastAPI(title="Project 4")

@app.get("/health")
def health(response: Response):
    healthPayload = {
        "status": "ok"
    }
    response.status_code = status.HTTP_200_OK
    return healthPayload
