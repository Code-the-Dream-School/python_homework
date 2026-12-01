from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Task 6: 

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://owasp.org/Top10/2025/")

vulnerabilities = driver.find_elements(
    By.XPATH, "//ol/li/a[contains(text(), ':2025')]"
)

results = []

for vulnerability in vulnerabilities:
    results.append({
        "Title": vulnerability.text,
        "Link": vulnerability.get_attribute("href")
    })

driver.quit()

print(results)

df = pd.DataFrame(results)
df.to_csv("owasp_top_10.csv", index=False)

print(df)