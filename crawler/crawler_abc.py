from abc import ABC, abstractmethod

class BaseCrawler(ABC):
    def __init__(self):
        super().__init__()


    @abstractmethod
    def validate_link(self, link:str):
        str

    @abstractmethod
    def extract(self, link:str):
        pass