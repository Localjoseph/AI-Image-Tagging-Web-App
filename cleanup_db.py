from pymongo import MongoClient

def cleanup_database():
    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client.image_db
    collection = db.images
    
    # Get all documents
    all_docs = list(collection.find())
    seen_files = set()
    deleted_count = 0
    
    # Iterate through documents and remove duplicates
    for doc in all_docs:
        file_path = doc.get('file_path')
        if file_path in seen_files:
            # This is a duplicate, delete it
            collection.delete_one({'_id': doc['_id']})
            deleted_count += 1
        else:
            seen_files.add(file_path)
    
    print(f"Cleaned up {deleted_count} duplicate entries")
    print(f"Total unique images: {len(seen_files)}")

if __name__ == "__main__":
    cleanup_database()
