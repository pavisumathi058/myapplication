from pymongo import MongoClient

con = MongoClient('mongodb+srv://pavithra:pavi@12345@clusterpavi.dlni8zt.mongodb.net/')

dp = con['crud']# Connects to "crud" database
col = dp['data']# Uses the "data" collection
print("connect")# just confirms connection

#install - pymongo,[pip install pymongo
