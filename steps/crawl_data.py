from zenml import step, get_step_context
from crawler.file_crawler import FileCrawler
from typing import Annotated




@step
def crawl_data(link:str) -> Annotated[int, "crawl_data"]:
    crawler = FileCrawler()
    count = crawler.extract(link)
    step_context = get_step_context()
    step_context.add_output_metadata(output_name="crawl_data", metadata={"data_count": count})
    return count
     