import requests
from bs4 import BeautifulSoup
import pandas as pd

title = []
price = []

# loop through pages 1 to 10
for j in range(1, 50):
    url = f'https://books.toscrape.com/catalogue/page-{j}.html'
    webpage = requests.get(url).text
    soup = BeautifulSoup(webpage, 'html.parser')

    # find all books on the page
    for i in soup.find_all('article', class_='product_pod'):
        book_title = i.h3.a['title']  # correct way to get title
        book_price = i.find('p', class_='price_color').text
        title.append(book_title)
        price.append(book_price)

# make dataframe once, after loop ends
d = {'Title': title, 'Price': price}
df = pd.DataFrame(d)

print(df.head())  # show first 5 rows
df.to_csv('books_data.csv', index=False)
print("✅ Data saved to books_data.csv successfully!")
