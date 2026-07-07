import requests
from bs4 import BeautifulSoup

# Step 1: Fetch the HTML content from the website
url = "https://books.toscrape.com/"
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:

    # Step 2: Parse the HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Find all book containers on the page
    books = soup.find_all("article", class_="product_pod")

    print(f"--- Scraping Data from {url} ---\n")

    # Step 4: Loop through each book and extract the details
    for book in books:

        # Extract the title
        title = book.h3.a["title"]

        # Extract the price
        price = book.find("p", class_="price_color").text.strip()

        # Extract availability
        stock = book.find("p", class_="instock availability").text.strip()

        # Display the data
        print(f"Title : {title}")
        print(f"Price : {price}")
        print(f"Stock : {stock}")
        print("-" * 40)

else:
    print("Failed to retrieve the webpage.")