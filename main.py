import requests
from bs4 import BeautifulSoup
from typing import List

class NewsScraper:
    """
    A simple news website scraper that extracts headlines from a given URL.
    
    Attributes:
        url (str): The URL of the news website to scrape.
    """

    def __init__(self, url: str):
        self.url = url

    def _get_html(self) -> str:
        """
        Send a GET request to the URL and return the HTML response.
        
        Returns:
            str: The HTML content of the webpage.
        """
        try:
            response = requests.get(self.url)
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching URL: {e}")
            return None

    def _parse_html(self, html: str) -> List[str]:
        """
        Parse the HTML content using BeautifulSoup and extract headlines.
        
        Args:
            html (str): The HTML content to parse.
        
        Returns:
            List[str]: A list of extracted headlines.
        """
        soup = BeautifulSoup(html, 'html.parser')
        headlines = [h.text.strip() for h in soup.find_all('h2', class_='headline')]
        return headlines

    def scrape(self) -> List[str]:
        """
        Scrape the news website and extract headlines.
        
        Returns:
            List[str]: A list of extracted headlines.
        """
        html = self._get_html()
        if not html:
            return []
        return self._parse_html(html)


def main():
    url = "https://www.example.com/news"
    scraper = NewsScraper(url)
    headlines = scraper.scrape()
    print(headlines)


if __name__ == "__main__":
    main()