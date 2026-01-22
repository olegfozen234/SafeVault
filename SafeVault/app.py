from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, User
from auth import hash_password, verify_password

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SafeVault")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register")
def register(username: str, password: str, role: str, db: Session = Depends(get_db)):
    if len(username) < 3 or len(password) < 6:
        raise HTTPException(status_code=400, detail="Invalid input")

    user = User(
        username=username,
        password=hash_password(password),
        role=role
    )
    db.add(user)
    db.commit()
    return {"message": "User registered"}

@app.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "role": user.role}

@app.get("/admin")
def admin_panel(role: str):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Access denied")
    return {"message": "Welcome admin"}
