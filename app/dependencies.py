from app.db.database import sessionlocal
def get_current_user():
    # Placeholder for user authentication logic
    return {"username": "testuser", "email": "testuser@example.com", "id": 1}
def get_db():
        db = sessionlocal()
        try:
            yield db
        finally:
            db.close()