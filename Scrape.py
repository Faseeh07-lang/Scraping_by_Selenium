from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com/")

my_list = []
categories = driver.find_elements(By.XPATH, "//div[@class='side_categories']//li/a")

for i in range(len(categories)):
    categories = driver.find_elements(By.XPATH, "//div[@class='side_categories']//li/a")
    
    if i == 0:
        continue
    
    categories[i].click()
    time.sleep(1)

    category_name = driver.find_element(By.XPATH, '//*[@id="default"]/div/div/div/div/div[1]/h1').text
    print("Category:", category_name)

    books = driver.find_elements(By.XPATH, "//h3/a")

    for j in range(len(books)):
        books = driver.find_elements(By.XPATH, "//h3/a")
        books[j].click()
        time.sleep(1)

        data = {}
        data["CategoryName"] = category_name
        data["Title"] = driver.find_element(By.XPATH, "//h1").text
        data["Price"] = driver.find_element(By.XPATH, "//p[@class='price_color']").text

        try:
            data["Description"] = driver.find_element(By.XPATH, "//div[@id='product_description']/following-sibling::p").text
        except:
            data["Description"] = "No description"

        my_list.append(data)
        print(data)

        driver.back()
        time.sleep(1)

    driver.back()
    time.sleep(1)

keys = my_list[0].keys()
with open("data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(my_list)

print("Scraping Complete!")
