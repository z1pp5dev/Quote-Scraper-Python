
# Quote Scraper

A lightweight, layered Python web scraper built to extract inspirational quotes, authors, and topic tags from Quotes to Scrape and export the cleaned records to a structured CSV file.

## Features

1. Layered Architecture: Organized cleanly into configuration, HTTP fetching, DOM parsing, and data export sections.

2. Defensive Extraction: Uses None checks and fallback values ("N/A" and "Unknown") to prevent crashes if HTML elements are missing.

3. Error Handling: Wraps network requests in a try/except block using requests.exceptions.RequestException and raise_for_status() to fail gracefully on connection or HTTP errors.

4. CSV Export: Collects parsed items into structured dictionaries and exports them cleanly to Scraped_Data.csv using pandas.
## Tech Stack

Python 3

Requests (requests) — HTTP GET requests and timeout/error handling

BeautifulSoup 4 (beautifulsoup4) — HTML parsing and element extraction

Pandas (pandas) — Tabular data structuring and CSV export
## Prerequisites & Installation

Clone or open the project directory:
```bash
cd quote-scraper
```

# Create and activate a virtual environment:

# Windows
```bash
python -m venv venv
venv\Scripts\activate
```

# macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```


Install required dependencies:
```bash
pip install -r requirements.txt
```

# Usage

Verify your target URL and output filename in the Paths/Variable Config layer of your script:

url = "https://quotes.toscrape.com/tag/inspirational/"
output_file = "Scraped_Data.csv"


Run the script from your active virtual environment:
```bash
python scraper.py
```

Check the generated Scraped_Data.csv file in the project folder to view the exported Text, Author, and Tags columns.l
## Ethical Scraping Notes

 Built for educational practice against a dedicated scraping sandbox (quotes.toscrape.com). 
 Includes a User-Agent header and a request timeout to keep network behavior predictable and polite.
## 🚀 About Me
I'm am a independent backend devleoper, looking to create and share helpful and meaningfull projects and programs for all to use!
## Support

For support, email z1pp5.dev02@gmail.com


