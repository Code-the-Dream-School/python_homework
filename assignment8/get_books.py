# Task 1:


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import json

# Task 2: 

# Task 3:

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://books.toscrape.com/")

books = driver.find_elements(
    By.CSS_SELECTOR, "article.product_pod"
)

results = []

for book in books:
    title = book.find_element(
        By.CSS_SELECTOR, "h3 a"
    ).get_attribute("title")

    price = book.find_element(
        By.CSS_SELECTOR, "p.price_color"
    ).text

    rating = book.find_element(
        By.CSS_SELECTOR, "p.star-rating"
    ).get_attribute("class").split()[1]

    results.append({
        "Title": title,
        "Price": price,
        "Rating": rating
    })

driver.quit()

df = pd.DataFrame(results)
print(df)

# Task 4: 

df.to_csv("get_books.csv", index=False)

with open("get_books.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)


