import csv

from selenium import webdriver


def parsing():
    driver = webdriver.Chrome()
    data = []

    for page in range(1, 4):
        driver.get(f"http://quotes.toscrape.com/page/{page}/")
        
        for quote in driver.find_elements("css selector", "div.quote"):
            data.append([
                quote.find_element("css selector", "small.author").text,
                quote.find_element("css selector", "span.text").text,
                quote.find_element("css selector", "div.tags").text
                ])

    driver.quit()
    return data

def main():
    data = parsing()
    with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(data)

if __name__ == '__main__':
    main()