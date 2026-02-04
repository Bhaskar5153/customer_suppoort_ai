from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.data_ingestion.load import load_data
from app.services.llm import generate_response

DATA_FILE_PATH = r"app/data/customer_support_tickets.csv"

try:
    dataset_summary = load_data(DATA_FILE_PATH)
except Exception as e:
    dataset_summary = ""
    print(f"Error loading the dataset: {e}")


app = FastAPI(title="Customer Support AI", version="1.0.0")

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str



@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    
    if not dataset_summary:
        raise HTTPException(status_code=500, detail="Dataset is not available")
    try:
        answer = generate_response(context=dataset_summary, question=request.question)
        return AnswerResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {e}")
    