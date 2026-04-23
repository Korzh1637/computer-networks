import csv
import argparse

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def parsing(url):
    data = []
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.binary_location = "/usr/bin/google-chrome"

    with webdriver.Chrome(options=options) as driver:
        for page in range(1, 4):
            base_url = url.split("/page/")[0]
            page_url = f"{base_url}/page/{page}/"
            
            driver.get(page_url)

            for quote in driver.find_elements("css selector", "div.quote"):
                author = quote.find_element("css selector", "small.author").text
                text = quote.find_element("css selector", "span.text").text
                tags = quote.find_element("css selector", "div.tags").text
                
                tags_count = len(tags.replace("Tags:", "").strip().split())
                data.append([author, text, tags, tags_count])
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True, help="URL для парсинга")
    args = parser.parse_args()
    
    data = parsing(args.url)
    with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Автор", "Цитата", "Теги", "Количество тегов", "Время парсинга"])
        writer.writerows(data)

if __name__ == '__main__':
    main()