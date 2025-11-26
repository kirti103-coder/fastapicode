from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["school_records"]
students_records = db["students_records"]