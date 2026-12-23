from zenml import pipeline
from steps.crawl_data import crawl_data
import database

@pipeline
def etl(link:str) -> bool:
    data_count = crawl_data(link)
    return True

