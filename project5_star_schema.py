# ============================================================
# PROJECT 5: Star Schema for Sales Data Warehouse
# ============================================================
# Star Schema = 1 Fact Table (center) + Multiple Dimension Tables (around it)

import sqlite3

# ---------- Connect to Database ----------
conn = sqlite3.connect("sales_dw.db")
cur = conn.cursor()

# ---------- Drop old tables (if any) ----------
for table in ["FactSales", "DimCustomer", "DimProduct", "DimStore", "DimDate"]:
    cur.execute(f"DROP TABLE IF EXISTS {table}")

# ---------- Create Dimension Tables ----------
cur.execute("""
CREATE TABLE DimCustomer (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT,
    City TEXT
)""")

cur.execute("""
CREATE TABLE DimProduct (
    ProductID INTEGER PRIMARY KEY,
    ProductName TEXT,
    Category TEXT,
    Price REAL
)""")

cur.execute("""
CREATE TABLE DimStore (
    StoreID INTEGER PRIMARY KEY,
    StoreName TEXT,
    Location TEXT
)""")

cur.execute("""
CREATE TABLE DimDate (
    DateID INTEGER PRIMARY KEY,
    Date TEXT,
    Month TEXT,
    Year INTEGER
)""")

# ---------- Create Fact Table ----------
cur.execute("""
CREATE TABLE FactSales (
    SaleID INTEGER PRIMARY KEY,
    CustomerID INTEGER,
    ProductID INTEGER,
    StoreID INTEGER,
    DateID INTEGER,
    Quantity INTEGER,
    TotalAmount REAL
)""")

print("✅ Tables created successfully!\n")

# ---------- Insert Sample Data ----------
customers = [(1, "Aman", "Delhi"),
             (2, "Riya", "Mumbai"),
             (3, "Rohan", "Bangalore")]

products = [(101, "Laptop", "Electronics", 60000),
            (102, "Shoes", "Fashion", 2500),
            (103, "Book", "Education", 400)]

stores = [(11, "BigMart", "Delhi"),
          (12, "MegaShop", "Mumbai")]

dates = [(1001, "2024-01-15", "January", 2024),
         (1002, "2024-02-10", "February", 2024),
         (1003, "2024-03-05", "March", 2024)]

sales = [(1, 1, 101, 11, 1001, 1, 60000),
         (2, 2, 102, 12, 1002, 2, 5000),
         (3, 3, 103, 11, 1003, 5, 2000),
         (4, 1, 102, 11, 1003, 1, 2500)]

cur.executemany("INSERT INTO DimCustomer VALUES (?,?,?)", customers)
cur.executemany("INSERT INTO DimProduct VALUES (?,?,?,?)", products)
cur.executemany("INSERT INTO DimStore VALUES (?,?,?)", stores)
cur.executemany("INSERT INTO DimDate VALUES (?,?,?,?)", dates)
cur.executemany("INSERT INTO FactSales VALUES (?,?,?,?,?,?,?)", sales)

conn.commit()
print("✅ Sample data inserted!\n")

# ---------- Query 1: Show All Sales (Joining All Tables) ----------
print("===== 📊 Full Sales Report =====")
query1 = """
SELECT c.Name AS Customer, p.ProductName AS Product, 
       s.StoreName AS Store, d.Date AS SaleDate,
       f.Quantity, f.TotalAmount
FROM FactSales f
JOIN DimCustomer c ON f.CustomerID = c.CustomerID
JOIN DimProduct p ON f.ProductID = p.ProductID
JOIN DimStore s ON f.StoreID = s.StoreID
JOIN DimDate d ON f.DateID = d.DateID
"""
for row in cur.execute(query1):
    print(row)

# ---------- Query 2: Total Sales by Category ----------
print("\n===== 💰 Total Sales by Category =====")
query2 = """
SELECT p.Category, SUM(f.TotalAmount) AS Revenue
FROM FactSales f
JOIN DimProduct p ON f.ProductID = p.ProductID
GROUP BY p.Category
"""
for row in cur.execute(query2):
    print(row)

# ---------- Query 3: Sales by City ----------
print("\n===== 🏙️ Sales by Customer City =====")
query3 = """
SELECT c.City, SUM(f.TotalAmount) AS Revenue
FROM FactSales f
JOIN DimCustomer c ON f.CustomerID = c.CustomerID
GROUP BY c.City
"""
for row in cur.execute(query3):
    print(row)

conn.close()
print("\n🎉 Star Schema created successfully in 'sales_dw.db'")