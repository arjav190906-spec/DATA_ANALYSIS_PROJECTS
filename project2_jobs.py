import requests
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

for job in jobs:
    title = job.find("h2").text.strip()
    company = job.find("h3").text.strip()
    location = job.find("p", class_="location").text.strip()

    print(title, company, location)

#store data in pandas

import pandas as pd

data = []

for job in jobs:
    title = job.find("h2").text.strip()
    company = job.find("h3").text.strip()
    location = job.find("p", class_="location").text.strip()

    data.append([title, company, location])

df = pd.DataFrame(data, columns=["Title", "Company", "Location"])

print(df.head())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Add new column (timestamp)
df["Scraped_Date"] = pd.Timestamp.now()

print(df)

import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="chhayavikas03",
        port = 3306, 
        database="etl_project"
    )
    print("✅ Connected Successfully")

except Exception as e:
    print("❌ Error:", e)   
