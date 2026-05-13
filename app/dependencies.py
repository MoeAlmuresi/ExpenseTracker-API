from app.database import SessionLocal

def get_db():
    # Open a new database session
    db = SessionLocal()
    try:
        # Yield the session to the endpoint
        # The endpoint runs here while the session is open
        yield db
    finally:
        # Always close the session when the request is done
        # Finally ensures this runs even if an error occurs
        db.close()