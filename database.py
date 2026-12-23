from pymongo import MongoClient
from bunnet import init_bunnet
from models import DataDocument
from settings import settings


client = MongoClient(settings.MONGODB_URL)

init_bunnet(client["Manhattan"], document_models=[DataDocument])



