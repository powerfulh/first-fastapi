from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "서버 잘 돌아갑니다"}