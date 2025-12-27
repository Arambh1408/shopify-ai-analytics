from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class QuestionRequest(BaseModel):
    store_id: str
    question: str

@app.post("/analyze")
def analyze_question(data: QuestionRequest):
    question = data.question.lower()

    if "top" in question and "sell" in question:
        answer = "Your top selling product last week was T-shirt with 120 units sold."
        confidence = "high"
    elif "inventory" in question:
        answer = "Based on recent sales, you should reorder around 70 units."
        confidence = "medium"
    else:
        answer = "I need more details to answer this question."
        confidence = "low"

    return {
        "answer": answer,
        "confidence": confidence
    }
