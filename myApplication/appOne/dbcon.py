
from pymongo import MongoClient

con = MongoClient('mongodb+srv://pavithra:pavithra12345@clusterpavi.dlni8zt.mongodb.net/')

dp = con['crud']# Connects to "crud" database
col = dp['data']# Uses the "data" collection
print("connect")# just confirms connection

#install - pymongo,[pip install pymongo
'''
import urllib.parse
from pymongo import MongoClient

# Your username and password (potentially containing special characters)
raw_username = "pavithra"
raw_password = "pavi@12345"

escaped_username = urllib.parse.quote_plus(raw_username)
escaped_password = urllib.parse.quote_plus(raw_password)

mongo_uri = f"mongodb://{escaped_username}:{escaped_password}@localhost:27017/mydatabase"

con = MongoClient(mongo_uri)
print(mongo_uri)
dp = con['crud']# Connects to "crud" database
col = dp['data']# Uses the "data" collection
'''