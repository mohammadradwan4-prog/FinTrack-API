from fastapi import FastAPI
from models import Expense,Expense_category
import uvicorn
from uuid import uuid4
from fastapi.responses import RedirectResponse
import os
import csv
app=FastAPI()
@app.get("/")
async def get_2():
    return RedirectResponse(url="/docs")
CSV_file="My_expenses.csv"
db=[]
@app.get("/")
async def root():
    return{"message": "Welcome to Muhammad FinTech System"}
@app.get("/expenses")
async def get_expenses():
    return db
@app.get("/expenses/total")
async def get_expenses_total():
    total = 0.0
    if not os.path.exists(CSV_file):
        return {"total_spent": 0.0, "message": "no records found"}
    
    with open(CSV_file, mode="r", encoding="utf-16") as f:
        reader = csv.DictReader(f)
        for row in reader:
            
            total += float(row["amount"])
            
    return {"total_spent": total, "status": "success"}
@app.post("/expenses")
async def create_expense(expense: Expense):
    expense.id = uuid4()
    
    # تجهيز البيانات في قاموس (Dictionary) عشان نستخدمها مرتين
    expense_data = {
        "id": str(expense.id),
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category.value
    }
    
    file_exists = os.path.exists(CSV_file)
    
    with open(CSV_file, mode="a", newline="", encoding="utf-16") as f:
        fieldnames = ["id", "title", "amount", "category"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        if not file_exists:
            writer.writeheader()
            
        # تخزين البيانات في ملف الـ CSV
        writer.writerow(expense_data)
    
    # هون التعديل: بنخلي السيرفر يرجعلك كل البيانات اللي تخزنت
    return {
        "status": "success",
        "data": expense_data
    }

@app.post("/expenses")
async def create_expense(expense: Expense):
    expense.id = uuid4()
    
    
    expense_dict = {
        "id": str(expense.id),
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category.value
    }
    
    file_exists = os.path.exists(CSV_file)
    with open(CSV_file, mode="a", newline="", encoding="utf-16") as f:
        fieldnames = ["id", "title", "amount", "category"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense_dict)
    
    
    return {"status": "success", "data": expense_dict}


