# Small Online Shop Orders Analysis System
## Project No. 34: Python and Pandas Mini Project

---

## Project Title
**Small Online Shop Orders Analysis System**

---

## Project Introduction

This is a beginner-friendly Python and Pandas project designed to teach data analysis fundamentals. The project loads online shopping order data from a CSV file, performs data cleaning, and answers important business questions about the shop's performance.

This project is perfect for beginners learning Python and Pandas because it covers all the essential concepts in a simple, understandable way.

---

## Project Objectives

The main goals of this project are to:

1. **Learn to read CSV files** using Pandas
2. **Understand data structure** using `info()` and `describe()`
3. **Handle missing data** using `fillna()` and `isnull()`
4. **Clean incorrect data types** using `pd.to_numeric()`
5. **Validate user input** to prevent crashes
6. **Filter and group data** using `groupby()`
7. **Calculate business metrics** (return rate, cancellation rate, revenue)
8. **Answer real-world business questions** using the dataset

---

## Dataset Description

### File: `online_shop_orders.csv`

This CSV file contains online shopping order records with the following columns:

| Column | Description | Data Type |
|--------|-------------|-----------|
| **order_id** | Unique order identifier | Integer |
| **city** | City where the order was placed | Text |
| **product** | Name of the product ordered | Text |
| **qty** | Quantity ordered | Integer |
| **amount** | Total order amount in currency | Float/Decimal |
| **status** | Order status (Delivered, Returned, Cancelled, Pending) | Text |

### Data Quality Issues (Real-world scenarios)

The dataset includes intentional data quality issues to teach you data cleaning:

- **Missing city names** (blank cells)
- **Missing product names** (blank cells)
- **Non-numeric quantities** (e.g., "two" instead of 2)
- **Non-numeric amounts** (e.g., "not available")
- **Zero or negative quantities** (data entry errors)
- **Extra spaces** in text fields
- **Inconsistent capitalization** in product names

These issues represent real-world data challenges!

---

## Python Requirements

### How to Check Python Version

Open command prompt and type:
```bash
python --version
```

You should have **Python 3.6 or higher** installed.

If you don't have Python installed:
1. Download from: https://www.python.org/downloads/
2. During installation, **check "Add Python to PATH"**
3. Click Install

---

## How to Install Pandas

Pandas is an external library that must be installed separately.

### Step 1: Open Command Prompt
- Press `Windows + R`
- Type `cmd` and press Enter

### Step 2: Install Pandas
Type this command:
```bash
pip install pandas
```

Wait for the installation to complete. You should see "Successfully installed pandas".

### Step 3: Verify Installation
```bash
pip show pandas
```

You should see pandas version information.

---

## How to Run the Project

### Step 1: Navigate to Project Folder

Open command prompt and type:
```bash
cd C:\Users\uk248\Downloads\Small_Online_Shop_Project
```

Replace the path if your project folder is in a different location.

### Step 2: Run the Python Script

Type this command:
```bash
python online_shop_project.py
```

### Step 3: Interact with the Program

The program will:
1. Load and display the CSV data
2. Show data structure and statistics
3. Clean the data
4. Calculate business metrics
5. Ask you to enter a new order manually
6. Validate your input
7. Display the final analysis report

When prompted to enter data:
- Type a city name (e.g., Karachi)
- Type a product name (e.g., Laptop)
- Type a quantity (e.g., 2)
- Type an amount (e.g., 5000)
- Answer yes/no to add more orders

---

## Expected Results

### Output Section 1: Data Loading
The program displays the first 5 rows of the CSV file showing all order columns.

### Output Section 2: Data Structure
Shows:
- Column names and data types
- Number of rows and columns
- Basic statistics (count, mean, std, min, max)

### Output Section 3: Missing Values
Shows how many missing values are in each column before cleaning.

### Output Section 4: Data Cleaning
Shows:
- City column cleaned
- Product column cleaned
- Quantity column cleaned
- Amount column cleaned
- Status column cleaned

### Output Section 5: Lists and Dictionaries
Shows Python lists and dictionaries created from the data.

### Output Section 6: Basic Metrics
Shows totals for:
- Total orders
- Returned orders
- Cancelled orders
- Delivered orders
- Pending orders

### Output Section 7: Orders Per City
Shows how many orders come from each city using `groupby()`.

**Example:**
```
Orders from each city:
  Timergara: 5 order(s)
  Dir: 4 order(s)
  Malakand: 4 order(s)
  Unknown: 1 order(s)
```

### Output Section 8: Return Rate
Shows the percentage of returned orders.

**Formula:** `(Returned Orders / Total Orders) × 100`

**Example:**
```
Return Rate: (2 / 14) × 100 = 14.29%
```

### Output Section 9: Cancellation Rate
Shows the percentage of cancelled orders.

**Formula:** `(Cancelled Orders / Total Orders) × 100`

**Example:**
```
Cancellation Rate: (2 / 14) × 100 = 14.29%
```

### Output Section 10: Delivered Revenue
Shows total revenue from only delivered orders (excludes returned, cancelled, and pending).

**Formula:** `Sum of Amount where Status = "Delivered"`

**Example:**
```
Total Delivered Revenue: 598,500
```

### Output Section 11: User Input
The program asks you to enter order details with validation:
- City cannot be empty
- Product name cannot be empty
- Quantity must be positive
- Amount must be non-negative

Invalid inputs are rejected with error messages.

### Output Section 12: Final Summary
Shows the final answers to all four business questions.

---

## Conclusion

This project teaches you:

✓ How to read CSV files with Pandas  
✓ How to clean and prepare data for analysis  
✓ How to handle missing and incorrect data  
✓ How to validate user input  
✓ How to use Python fundamentals (loops, conditionals, variables, lists, dictionaries)  
✓ How to use Pandas operations (groupby, filtering, aggregation)  
✓ How to answer real business questions with code  

After completing this project, you will be able to:
- Load and analyze any CSV dataset
- Clean real-world messy data
- Calculate business metrics
- Present findings in a clear report
- Explain your code to teachers and colleagues

Good luck with your project! 🎓

---

## Support

If you encounter errors:

1. **ModuleNotFoundError: No module named 'pandas'**
   - Pandas is not installed. Run: `pip install pandas`

2. **FileNotFoundError: online_shop_orders.csv**
   - CSV file is missing or not in the same folder as the script

3. **ValueError or TypeError during input**
   - Enter valid data types (numbers for quantity and amount)

4. **Division by zero error**
   - The program includes `if` statements to prevent this

---

**Author:** Beginner Data Science Student  
**Date:** December 2026  
**Course:** BS Data Science
