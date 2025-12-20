from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

# MongoDB connection
MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/shoekart')

class Database:
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._client = MongoClient(MONGODB_URI)
            db_name = MONGODB_URI.split('/')[-1]
            cls._db = cls._client[db_name]
        return cls._instance
    
    @property
    def db(self):
        return self._db
    
    @property
    def users(self):
        return self._db.users
    
    @property
    def shoes(self):
        return self._db.shoes
    
    @property
    def carts(self):
        return self._db.carts
    
    @property
    def orders(self):
        return self._db.orders
    
    def close(self):
        if self._client:
            self._client.close()

# Create a singleton instance
db = Database()
