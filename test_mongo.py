from pymongo import MongoClient
from certifi import where

uri = "mongodb+srv://christinanguyen453_db_user:CS4400@cluster0.5latps3.mongodb.net/"

client = MongoClient(
    uri,
    tlsCAFile=where(),
    serverSelectionTimeoutMS=10000
)

try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")

except Exception as e:
    print("Connection failed:")
    print(e)

finally:
    client.close()
