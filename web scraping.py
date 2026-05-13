import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_ecommerce():
    
    url = "http://books.toscrape.com/"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    print("Starting the scraping process...")
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        products = []

        
        items = soup.find_all('article', class_='product_pod')

        for item in items:
            title = item.h3.a['title']
            price = item.find('p', class_='price_color').text
            stock = item.find('p', class_='instock availability').text.strip()
            
            products.append({
                'Product Name': title,
                'Price': price,
                'Stock Status': stock
            })
        
        
        df = pd.DataFrame(products)
        df.to_csv('ecommerce_data.csv', index=False)
        print("Success! Data saved to 'ecommerce_data.csv'.")
    else:
        print(f"Failed to connect. Status code: {response.status_code}")

if __name__ == "__main__":
    scrape_ecommerce()
