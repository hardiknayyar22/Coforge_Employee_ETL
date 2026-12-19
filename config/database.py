from sqlalchemy import create_engine
from sqlalchemy.engine import URL
 
from config.settings import(
    DB_HOST,
    DB_NAME,
    DB_PASSWORD,
    DB_USER,
    DB_PORT
)
 
from sqlalchemy.orm import DeclarativeBase, sessionmaker
 
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    port=DB_PORT,
    password=DB_PASSWORD,
    host=DB_HOST,
    database=DB_NAME
)
 
engine = create_engine(
    DATABASE_URL
)
 
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
 
class Base(DeclarativeBase):
    pass
 
def get_db():
    db = SessionLocal()
 
    try:
        yield db
    finally:
        db.close()
