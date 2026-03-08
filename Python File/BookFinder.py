import requests
from bs4 import BeautifulSoup
import csv
import os
session = requests.Session()
finlandiaresults = []
BWresults = []
headers = { #headers to mimic a real browser and avoid being blocked by the website
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-GB,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9",
    "Connection": "keep-alive",
}

def search_finlandiakirja(query): #searches for the book in Finlandiakirja and saves 10 results in a list
    url = f"https://www.finlandiakirja.fi/fi/haku/{query}"

    response = session.get(url, headers=headers) #sends a GET request to the website with the search query and headers
    if response.status_code == 200: #checks if the request was successful (status code 200) before parsing the HTML content
        soup=BeautifulSoup(response.text, 'html.parser')
        books = soup.select("li.product-item")[:10] # Get only the first 10 results
        for book in books: #iterates through the book elements and extracts the title, price, and link for each book, then saves them in a list of dictionaries
            title_tag = book.select_one(".product-item-link")
            price_tag = book.select_one(".price")

            if title_tag and price_tag:
                title = title_tag.text.strip()
                link = title_tag['href']
                price = price_tag.text.strip()

                finlandiaresults.append({
                    "title": title,
                    "price": price,
                    "link": link, 
                    "store" : "Finlandiakirja"
                })
    else:
        print("Failed to retrieve data from Finlandiakirja.")



def search_BWB(query): #searches for the book in Better World Books and saves 10 results in a list
    url = f"https://blackwells.co.uk/bookshop/search/?format=&keyword={query}"

    response = session.get(url, headers=headers)
    if response.status_code == 200:
        soup=BeautifulSoup(response.text, 'html.parser')
        books = soup.select("li.search-result__item")[:10] # Get only the first 10 results
        for book in books:
            title_tag = book.select_one(".product-title")
            price_tag = book.select_one(".product-price--current")
            link_tag = book.select_one("a.product-name")

            if title_tag and price_tag and link_tag: #iterates through the book elements and extracts the title, price, and link for each book, then saves them in a list of dictionaries
                title = title_tag.text.strip()
                price = price_tag.text.strip()
                link = "https://blackwells.co.uk" + link_tag["href"]


                BWresults.append({
                    "title": title,
                    "price": price,
                    "link": link,
                    "store": "BlackWells"
                })
    else:
        print("Failed to retrieve data from Better World Books.")

book = input("Enter the name of the book you want to search for: ") #prompts the user to enter the name of the book they want to search for and stores it in a variable called "book"

query = book.replace(" ", "+") #replaces spaces in the book name with "+" to create a valid search query for the URLs

search_finlandiakirja(query)
search_BWB(query)


with open('results.csv', 'w', newline='', encoding='utf-8') as file: #saves the results in a csv file, overwriting the previous results
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Link", "Store"])

    for book in finlandiaresults + BWresults:
        writer.writerow([book["title"], book["price"], book["link"], book["store"]]) #writes the results to the csv file, combining the results from both stores

with open('results.txt', 'w', encoding='utf-8') as txtfile: #saves the results in a txt file, overwriting the previous results
    txtfile.write(f"===== finlandiakirja results=====\n\n")
    for book in finlandiaresults: #writes the results to the txt file, combining the results from both stores
        txtfile.write(f"Title: {book['title']}\n")
        txtfile.write(f"Price: {book['price']}\n")
        txtfile.write(f"Link: {book['link']}\n")
        txtfile.write(f"Store: {book['store']}\n")
        txtfile.write("-" * 40 + "\n")
    txtfile.write(f"\n===== BlackWells results=====\n\n")
    for book in BWresults: #writes the results to the txt file, combining the results from both stores
        txtfile.write(f"Title: {book['title']}\n")
        txtfile.write(f"Price: {book['price']}\n")
        txtfile.write(f"Link: {book['link']}\n")
        txtfile.write(f"Store: {book['store']}\n")
        txtfile.write("-" * 40 + "\n"
        )
print("Results saved!")
print("CSV file location:", os.path.abspath("results.csv"))
print("Text file location:", os.path.abspath("results.txt"))
input("Press Enter to exit...")