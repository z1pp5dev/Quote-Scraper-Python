import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import sys

url = "https://quotes.toscrape.com/tag/inspirational/"
headers = {"User-Agent": "Mozilla/5.0"}
output_file = "Scraped_Data.csv"

try:
  page = requests.get(url, headers=headers, timeout=3)
  page.raise_for_status()
except requests.exceptions.RequestException as e:
  print(f"Failed To Connect: {e}")
  sys.exit(1)

doc = BeautifulSoup(page.text, "html.parser")
data = []

quotes = doc.find_all('div', class_='quote')

for quote in quotes:
  item = {}
  text_tag = quote.find('span', class_='text')
  author_tag = quote.find('small', class_='author')

  quote_text = (
    text_tag.get_text(strip=True) if text_tag is not None else "N/A"
    )
  author_name = (
    author_tag.get_text(strip=True) if author_tag is not None else "Unknown"
    )
  item['Text'] = quote_text
  item['Author'] = author_name
  tags = []
  for tag in quote.find_all('a', class_='tag'):
    tags.append(tag.text)
  item['Tags'] = ", ".join(tags)

  data.append(item)

scrape_save = pd.DataFrame(data) #Use pandas pkg to save data
scrape_save.to_csv(output_file) #Writing to csv file with pandas
print(f"Successfully scraped the data from page: {url}, and saved to file: {output_file}")