from __future__ import annotations

from typing import Optional
from dataclasses import dataclass, field
from typing import List

# from sqlalchemy import Column, ForeignKey, Integer, String

# from sqlalchemy.orm import registry, relationship
from sqlmodel import Field, Session, SQLModel, create_engine, Column, BigInteger, Integer, Date, Time
from pydantic import BaseModel
import datetime

@dataclass
class Interview(SQLModel, table=True):
 __tablename__ = "interviews"
 id: int = Field(default=None, sa_column=Column(Integer(), primary_key=True))
 name: str
 date: datetime.date = Field(default=None, sa_column=Column(Date(), primary_key=False))
 time: datetime.time = Field(default=None, sa_column=Column(Time(), primary_key=False))
 


class InterviewDTO(BaseModel):
    name: str
    date:datetime.date
    time: datetime.time
    url:str
    description: str