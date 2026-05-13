from fastapi import FastAPI, Depends, HTTPException
from app.database import Base, engine, SessionLocal
from sqlalchemy.orm import Session
from app.schemas import ExpenseBase, ExpenseCreate, ExpenseResponse, UserCreate, UserResponse, TokenResponse
from app.models import Expense, User
from app.auth import hash_password, verify_password, create_access_token, get_current_user
from app.dependencies import get_db
from datetime import date, timedelta
from typing import Optional

# Create the FastAPI app instance
app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables on startup
# Looks at all models that inherit from Base and creates their tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Expense Tracker API"}


@app.post("/expenses/", response_model=ExpenseResponse)
def create_expense(expense: ExpenseCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_expense = Expense(**expense.model_dump(), user_id=current_user.id)
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

@app.get("/expenses/", response_model=list[ExpenseResponse])
def read_expenses(
    filter: Optional[str] = None,
    start_date: Optional[date] = None, 
    end_date: Optional[date] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    ):
    query = db.query(Expense).filter(Expense.user_id == current_user.id)
    if filter == "past_week":
        start = date.today() - timedelta(days=7)
        query = query.filter(Expense.date >= start)
    elif filter == "past_month":
        start = date.today() - timedelta(days=30)
        query = query.filter(Expense.date >= start)
    elif filter == "last_3_months":
        start = date.today() - timedelta(days=90)
        query = query.filter(Expense.date >= start)
    elif filter == "custom":
        if start_date:
            query = query.filter(Expense.date >= start_date)
        if end_date:
            query = query.filter(Expense.date <= end_date)   
    return query.all()

@app.get("/expenses/{id}", response_model=ExpenseResponse)
def read_expense(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail='Expense not found.')
    if expense.user_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not authorized.')
    return expense

@app.put("/expenses/{id}", response_model=ExpenseResponse)
def update_expense(id: int, expense: ExpenseCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_expense = db.query(Expense).filter(Expense.id == id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail='Expense not found.')
    if db_expense.user_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not authorized.')
    for key, value in expense.model_dump().items():
        setattr(db_expense, key, value)
    db.commit()
    db.refresh(db_expense)
    return db_expense

@app.delete("/expenses/{id}")
def delete_hero(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_expense = db.query(Expense).filter(Expense.id == id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail='Expense not found.')
    if db_expense.user_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not authorized.')
    db.delete(db_expense)
    db.commit()
    return {"message" : "Expense deleted."}

@app.post("/auth/signup", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail='Email already registered.')
    
    hashed = hash_password(user.password)
    db_user = User(name=user.name, email=user.email, hashed_password=hashed)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/auth/login", response_model=TokenResponse)
def create_token(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if not existing_user:
        raise HTTPException(status_code=401, detail="User not found.")
    
    verified = verify_password(user.password, existing_user.hashed_password)

    if not verified:
        raise HTTPException(status_code=401, detail="Password is wrong.")
    
    access_token = create_access_token(data={"sub": existing_user.email})
    return {"access_token": access_token, "token_type": "bearer"}


    


