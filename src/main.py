from fastapi import FastAPI
from src.categorization_transaction.router import router as transaction_categorization_router

app = FastAPI(title="Instantly AI")
app.include_router(transaction_categorization_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}