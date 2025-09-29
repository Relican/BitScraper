import requests, os
from bs4 import BeautifulSoup
from time import sleep
from datetime import datetime

url = "https://coinmarketcap.com/currencies/bitcoin/"

def scrap_bitcoin_price(url):
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')

        item_prices = soup.find_all('span', attrs={
            "class": "sc-65e7f566-0 esyGGG base-text"
       })

        for price in item_prices:
            print(price.get_text(strip=True))

            with open(os.path.join(os.getcwd(), "BitCourse.txt"), "a") as file:
                file.write(str(datetime.now()) + ' | ' + str(price.get_text(strip=True)) + '\n')

    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")
        print(response)


while True:
    scrap_bitcoin_price(url)
    sleep(300)