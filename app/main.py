from fastapi import FastAPI
from skills.router import router as skills_router
from interviews.router import interview_router
import uvicorn
from db.db import create_all
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
 return {"app": "homeAPI"}
app.include_router(skills_router)
app.include_router(interview_router)

if (__name__ == "__main__"):
    create_all()
    try:
     uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as ex:
     print("main ex: ", ex)