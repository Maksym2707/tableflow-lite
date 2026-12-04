from fastapi import FastAPI

app = FastAPI(title="TableFlow Lite")

@app.get("/health")
def health():
    return {"status": "ok"}