import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"
response = requests.get(url)

if response.status_code == 200:
    print("Connected Successfully")
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("span", class_="text")
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for quote in quotes:
            print(quote.text)
            file.write(quote.text + "\n\n")
    print("Quotes saved successfully.")
else:
    print("Failed to connect")