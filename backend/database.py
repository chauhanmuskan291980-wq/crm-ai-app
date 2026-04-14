from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Ensure your password encoding is correct for PostgreSQL
DATABASE_URL = "postgresql://postgres:muskan%21%21%21%4000%24@localhost/CRM_DB"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# This was missing and caused your error
Base = declarative_base()