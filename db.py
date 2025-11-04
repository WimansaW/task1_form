from pymongo import MongoClient

# Replace <password> with your real password
MONGO_URI = "mongodb+srv://form_user:Form12345@cluster0.tgpu65c.mongodb.net/task_manager?retryWrites=true&w=majority&appName=Cluster0"

# Connect to MongoDB Atlas
client = MongoClient(MONGO_URI)

# Select database and collection
db = client["task_manager"]
collection = db["submitted_tasks"]


