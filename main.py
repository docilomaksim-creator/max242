import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/catalogue/page-1.html"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# знайти всі книги
books = soup.find_all("article", class_="product_pod")

for book in books:
    price = book.find("p", class_="price_color").text
    print(price)