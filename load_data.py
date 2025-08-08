import pymongo 
import pandas as pd

df=pd.read_csv("supply_chain_data_updated.csv")
client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["supply_chain_db"]
collection=db["sales_data"]

data=df.to_dict(orient="records")

collection.delete_many({})

collection.insert_many(data)