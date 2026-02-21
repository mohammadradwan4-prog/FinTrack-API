from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import RedirectResponse
import uvicorn
from enum import Enum
from typing import Optional,List
from uuid import UUID,uuid4
class Expense_category(str,Enum):
    food: str ="food"
    bills: str = "bills"
    transport: str ="transport"
    gym: str ="gym"
    university: str ="university"
    entertainment: str ="entertainment"
class Expense(BaseModel):
    id: Optional[UUID] = None
    title: str
    amount: float
    category: Expense_category
