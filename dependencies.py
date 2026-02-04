from db.database import SessionLocal

def connect_to_db():
    db = SessionLocal()
    try:
        print("Connct to DB")
        yield db
    finally:
        db.close()