#task6: import required libraries

from os import link

import pandas as pd

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

#task 6: set up chromewebdriver
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

driver.get("https://owasp.org/Top10/")

#task6: find all the top 10 vulnerabilities
vulnerabilities = driver.find_elements(
    By.XPATH, 
    "//h3[@id='top-102025-list']/following-sibling::ol[1]/li/a"
)

print("Number of vulnerabilities found:", len(vulnerabilities))

#extract vulnerability names and links
results = []

for vulnerability in vulnerabilities:
    title = vulnerability.text
    link = vulnerability.get_attribute("href")

    vulnerability_data = {
        "Title": title,
        "Link": link
    }

    results.append(vulnerability_data)

print(results)

#save the results to a CSV 
df = pd.DataFrame(results)
df.to_csv("assignment8/owasp_top_10.csv", index=False)
print(df)

#keep chrome open until user closes it
input("Press Enter to close the browser...")

driver.quit()
