from fastapi import FastAPI
from pydantic import BaseModel
from loader import load_documents
from chunker import chunk_text
from retriever import get_retrieve
from generator import generate_answer
from embedder import build_vectorstore

docs = load_documents("/Users/muhameddaniar/Desktop/MLProjects/RAG/data/ml_theory.txt")

if not docs:
    raise ValueError("No documents found in data path")

chunks = chunk_text(docs[0].page_content)
vectorstore = build_vectorstore(chunks)

app = FastAPI(title="RAG API Service")

class QuestionRequest(BaseModel):
    question: str
    history: str

@app.get('/')
def read_root():
    return {"message": "System is working..."}

@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        context = get_retrieve(question=request.question, vectorstore=vectorstore)

        # если context это список документов — делаем строку
        if isinstance(context, list):
            context = "\n\n".join([doc.page_content for doc in context])

        answer = generate_answer(question=request.question, context=context, history=request.history)

        return {
            "question": request.question,
            "answer": answer,
            "context": context
        }
    except Exception as e:
        return {"error": str(e)}
