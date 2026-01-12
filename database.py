from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

# Create an SQLite engine
engine = create_engine("sqlite:///vault.db")

# Create a configured "Session" class
SessionLocal = sessionmaker(bind=engine)

def init_db():
    # create all tables based on the models
    Base.metadata.create_all(engine)