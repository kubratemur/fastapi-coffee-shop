from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from fastapi import Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

app = FastAPI(title="Coffee Shop API ")


DATABASE_URL = "sqlite:///./coffee_shop.db"


engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class CoffeeModel(Base):
    __tablename__= "coffees"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    price = Column(Float)
    has_milk = Column(Boolean,default=False)

class CoffeeCreate(BaseModel):
    name: str
    price: float
    has_milk: bool = False

Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.post("/coffees/")
def create_coffee(coffee_data: CoffeeCreate, db: Session = Depends(get_db)):
    
    new_coffee = CoffeeModel(
        name=coffee_data.name, 
        price=coffee_data.price, 
        has_milk=coffee_data.has_milk
    )
    db.add(new_coffee)
    db.commit()
    db.refresh(new_coffee)
    return new_coffee

@app.get("/coffees/")
def get_coffees(db: Session = Depends(get_db)):
    coffees = db.query(CoffeeModel).all()
    return coffees