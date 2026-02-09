from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Use the service name "db" instead of localhost
DATABASE_URL = "postgresql://postgres:password@db:5432/notesdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
