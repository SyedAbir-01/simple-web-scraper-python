import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"


def scrape_books():
    response = requests.get(URL)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Price"])

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.replace("Â", "")
            writer.writerow([title, price])

    print("Data scraped and saved to books.csv")


if __name__ == "__main__":
    scrape_books()
