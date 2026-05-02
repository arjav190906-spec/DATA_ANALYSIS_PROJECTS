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

# DATA TRANSFORMATION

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

#LOAD

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="chhayavikas03",
    database="etl_project"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    company VARCHAR(255),
    location VARCHAR(255),
    scraped_date DATETIME
)
""")

for index, row in df.iterrows():
    cursor.execute("""
    INSERT INTO jobs (title, company, location, scraped_date)
    VALUES (%s, %s, %s, %s)
    """, (row['Title'], row['Company'], row['Location'], row['Scraped_Date']))

conn.commit()

cursor.execute("""
SELECT location, COUNT(*) 
FROM jobs 
GROUP BY location
""")

for row in cursor.fetchall():
    print(row)