from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError


def init_db():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000)
        client.server_info()  # Test connection
        db = client["crop_recommendation"]
        return db
    except (ConnectionError, ConfigurationError) as e:
        print(f"MongoDB Connection Error: {str(e)}")
        raise Exception("Failed to connect to MongoDB. Ensure mongod is running.")

def add_user(username, password):
    try:
        db = init_db()
        users = db["users"]
        if users.find_one({"username": username}):
            return False
        users.insert_one({"username": username, "password": password})  # Consider hashing passwords
        return True
    except Exception as e:
        print(f"Error adding user: {str(e)}")
        return False

def validate_user(username, password):
    try:
        db = init_db()
        users = db["users"]
        user = users.find_one({"username": username, "password": password})
        return user is not None
    except Exception as e:
        print(f"Error validating user: {str(e)}")
        return False

def save_feedback(username, rating, comment):
    try:
        db = init_db()
        feedback = db["feedback"]
        feedback.insert_one({"username": username, "rating": int(rating), "comment": comment})
        return True
    except Exception as e:
        print(f"Error saving feedback: {str(e)}")
        return False