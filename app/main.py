from fastapi import FastAPI

app = FastAPI(title="Simple HTTP API")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/hello")
def hello():
    return {"message": "Hello, welcome!"}
