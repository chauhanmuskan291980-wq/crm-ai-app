from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:muskan%21%21%21%4000%24@localhost/CRM_DB"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)