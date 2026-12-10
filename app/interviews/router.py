from fastapi import APIRouter, status, HTTPException
from db.db import engine, async_session_maker

# from sqlalchemy.orm import Session
# from sqlalchemy import select
from sqlmodel import Session, select,update, delete
from .models import InterviewDTO, Interview

interview_router = APIRouter(
    prefix = "/interview",
    tags = ["interview"]
)

@interview_router.post("/add/")
def create_interview(interview: InterviewDTO):
    print('interview data: ', interview);
    with Session(engine) as session :
        try:
            dbinterview = Interview(id=None, name = interview.name, date=interview.date,
                                    time=interview.time, url=interview.url,
                                      description=interview.description)
            session.add(dbinterview)
            print("interview inserted")
            session.commit()
            return {"name":interview.name}
        except Exception as ex:
            print("exception: ", ex)
            raise HTTPException(status_code=501, detail=f"ex : {ex}")
        finally:
            session.close()