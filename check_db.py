from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client.image_db
collection = db.images

# Print all documents in the collection
print("All documents in the collection:")
for doc in collection.find():
    print(f"\nImage ID: {doc.get('image_id')}")
    print(f"File Path: {doc.get('file_path')}")
    print(f"Tags: {doc.get('tags')}")
    print("-" * 50)
