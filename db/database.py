from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker,declarative_base


DATABASE_URL = "postgresql://neondb_owner:npg_3ZMmeRakGlI6@ep-steep-bird-adww0jb1-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autoflush = False,autocommit=False,bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()