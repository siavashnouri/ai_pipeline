from .crawler_abc import BaseCrawler
import json
from models import DataDocument
class FileCrawler(BaseCrawler):



    def validate_link(self, link):
        return True
    
    def extract(self, link) -> int:
        with open(link, "r") as f:
            data = json.load(f)

        documents = []
        for d in data:
            if d.get("content"):
                documents.append(DataDocument(type=d["type"], content=d["content"]))
            elif d.get("content_path"):
                with open(rf"./data/articles/{d.get("content_path")}", encoding="utf8") as f:
                    content = f.read()
                documents.append(DataDocument(type=d["type"], content=content))

        DataDocument.insert_many(documents=documents)
        return len(documents)