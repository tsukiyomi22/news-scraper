# News Website Scraper
Scrape news headlines from various websites.

## Features

* Automatically scrapes news headlines from a given website
* Supports multiple sources, including but not limited to:
	+ Google News
	+ BBC News
	+ Al Jazeera
* Optional: filter results by keyword or date range
* Output in JSON format for easy parsing

## Installation

```bash
pip install -r requirements.txt
```

## Usage Examples

### Basic Usage

```python
from news_scraper import NewsScraper

scraper = NewsScraper('https://www.google.com/news')
headlines = scraper.get_headlines()

for headline in headlines:
    print(headline['title'])
```

### Filtering Results

```python
from news_scraper import NewsScraper

scraper = NewsScraper('https://www.google.com/news', filter_keyword='politics')
filtered_headlines = scraper.get_headlines()

for headline in filtered_headlines:
    print(headline['title'])
```

## Note

This project uses a simple web scraping approach and may not be suitable for production use. Always ensure you have permission to scrape a website before running this script.

## Contributing
Contributions are welcome! Please submit pull requests with any feature enhancements or bug fixes.