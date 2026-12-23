from pymongo import MongoClient
from bunnet import init_bunnet
from models import DataDocument


client = MongoClient("mongodb://admin:admin@localhost:27017/")

init_bunnet(client["Manhattan"], document_models=[DataDocument])



