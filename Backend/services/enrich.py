import requests
from bs4 import BeautifulSoup

def get_company_info(url):

    try:
        response = requests.get(url)

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        title = soup.title.text if soup.title else "No title"

        description = "No description found"

        meta = soup.find(
            "meta",
            attrs={"name":"description"}
        )

        if meta:
            description = meta.get(
                "content",
                "No description"
            )

        return {
            "title": title,
            "description": description
        }

    except Exception as e:
        return {
            "error": str(e)
        }