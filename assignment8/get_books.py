import pandas as pd
import json

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

#Task3: set up chromewebdriver

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

#open books to scrape
driver.get("https://books.toscrape.com/")

#task 3 find all book listings

books = driver.find_elements(By.CLASS_NAME, "product_pod")

print("Number of books found:", len(books))

#extract book titles and prices

results = []

for book in books:
    title = book.find_element(By.TAG_NAME, "h3").find_element(
        By.TAG_NAME, "a"
    ).get_attribute("title")

    price = book.find_element(By.CLASS_NAME, "price_color").text

    rating_class = book.find_element(
        By.CLASS_NAME, "star-rating"
    ).get_attribute("class")

    rating = rating_class.split()[-1]  # Extract the rating from the class name

    book_data = {
        "Title": title,
        "Price": price,
        "Rating": rating
    }

    results.append(book_data)

#creating dataframe after the loop
df = pd.DataFrame(results)
print(df)

#task4: save the dataframe to a CSV and JSON file

df.to_csv("assignment8/get_books.csv", index=False)

with open("assignment8/get_books.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

#keep chrome open until user closes it
input("Press Enter to close the browser...")


driver.quit()

