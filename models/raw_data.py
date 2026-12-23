from bunnet import Document
from pydantic import Field
from typing import Literal





class DataDocument (Document):
    content: str = Field(...)
    type_: Literal["post", "article"] = Field(..., alias="type")


    class Settings:
        name="raw_data"







