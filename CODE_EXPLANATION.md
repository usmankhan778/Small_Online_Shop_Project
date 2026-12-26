# CODE EXPLANATION: Small Online Shop Orders Analysis System

This document explains every important section of the Python code step by step. Read this carefully to understand how the program works.

---

## TABLE OF CONTENTS

1. [Import Statement](#import-statement)
2. [Loading CSV File](#loading-csv-file)
3. [Understanding Data Structure](#understanding-data-structure)
4. [Checking Missing Values](#checking-missing-values)
5. [Data Cleaning](#data-cleaning)
6. [Lists and Dictionaries](#lists-and-dictionaries)
7. [Basic Metrics and If/Else](#basic-metrics-and-ifelse)
8. [For Loops](#for-loops)
9. [Analysis 1: Orders Per City (GroupBy)](#analysis-1-orders-per-city-groupby)
10. [Analysis 2: Return Rate](#analysis-2-return-rate)
11. [Analysis 3: Cancellation Rate](#analysis-3-cancellation-rate)
12. [Analysis 4: Delivered Revenue](#analysis-4-delivered-revenue)
13. [User Input Validation](#user-input-validation)
14. [Final Summary](#final-summary)

---

## IMPORT STATEMENT

### Code:
```python
import pandas as pd
```

### What Does This Do?

This line tells Python to load an external library called **Pandas**.

### Simple Definition:
A **library** is like a toolbox. It contains pre-written code that you can use to do common tasks without writing everything from scratch.

**Pandas** is a library for working with data tables (like Excel spreadsheets).

### How It Works:

- `import` = Load a library
- `pandas` = The library name
- `as pd` = Give it a short nickname (pd) to use later

### Example:

```python
import pandas as pd     # Load pandas library
df = pd.read_csv(...)   # Use pandas to read a CSV file
```

**Result:** Now you can use `pd` to access all pandas functions.

### Why Do We Need It?

Pandas makes it easy to:
- Read CSV files
- Clean data
- Filter rows
- Group data
- Calculate statistics

Without pandas, we'd have to write hundreds of lines of code!

---

## LOADING CSV FILE

### Code:
```python
df = pd.read_csv("online_shop_orders.csv")
```

### What Does This Do?

This line reads the CSV file and loads it into memory as a **DataFrame**.

### Simple Definition:

A **DataFrame** is a table with rows and columns. It's like an Excel spreadsheet inside Python.

**CSV** stands for "Comma Separated Values" — it's a simple file format where data is separated by commas.

### How It Works:

1. `pd.read_csv()` = Pandas function to read CSV files
2. `"online_shop_orders.csv"` = Name of the file to read
3. `df =` = Store the result in a variable called `df`

### Example:

If your CSV file looks like this:
```
order_id,city,product,qty,amount,status
101,Karachi,Laptop,1,80000,Delivered
102,Lahore,Mouse,2,2000,Delivered
```

After `pd.read_csv()`, it becomes a DataFrame:

```
   order_id    city  product  qty   amount     status
0       101  Karachi  Laptop    1  80000    Delivered
1       102  Lahore    Mouse    2   2000    Delivered
```

### Why Use It?

CSV files are common for storing data. This function converts them into a table format that's easy to work with in Python.

---

## UNDERSTANDING DATA STRUCTURE

### Code:
```python
print(df.head())
print(df.info())
print(df.describe())
```

### What Does This Do?

These three functions show you information about your DataFrame.

---

### 1. `df.head()`

**Purpose:** Show the first 5 rows of data

**Example Output:**
```
  order_id      city product  qty   amount      status
0      101  Timergara  Laptop    1    80000   Delivered
1      102       Dir   Mouse    2    2000    Delivered
2      103  Timergara Keyboard    1    3500    Returned
3      104  Malakand  Mobile    1   45000    Delivered
4      105       Dir   Laptop    1   75000    Cancelled
```

**Use it to:** Quickly see what your data looks like

---

### 2. `df.info()`

**Purpose:** Show the structure of the DataFrame (columns, data types, missing values)

**Example Output:**
```
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 20 entries, 0 to 19
Data columns (total 6 columns):
 #   Column    Non-Null Count  Dtype
---  ------    -----          -----
 0   order_id  20              int64
 1   city      19              object
 2   product   19              object
 3   qty       20              int64
 4   amount    19              float64
 5   status    20              object

dtypes: int64(2), float64(1), object(3)
```

**What This Tells You:**
- **Column names:** order_id, city, product, qty, amount, status
- **Data types:**
  - `int64` = Integer (whole number)
  - `float64` = Decimal number
  - `object` = Text
- **Non-Null Count:** How many values are NOT missing

**Use it to:** Understand your data types and find missing values

---

### 3. `df.describe()`

**Purpose:** Show statistical summary of numeric columns (count, mean, min, max, etc.)

**Example Output:**
```
      order_id      qty        amount
count      20.0   20.00  20.000000
mean      110.5    1.35  41550.000000
std         5.9    0.75  34285.555872
min       101.0    1.00  1800.000000
25%      105.8    1.00  3250.000000
50%      110.5    1.00  40000.000000
75%      115.2    2.00  75000.000000
max       120.0    3.00  90000.000000
```

**What This Tells You:**
- **count** = How many values (non-missing)
- **mean** = Average
- **std** = Standard deviation (how spread out the data is)
- **min** = Minimum value
- **max** = Maximum value
- **25%, 50%, 75%** = Quartiles (dividing data into quarters)

**Use it to:** Understand the range and distribution of numeric data

---

## CHECKING MISSING VALUES

### Code:
```python
missing_values = df.isnull().sum()
print(missing_values)
```

### What Does This Do?

Counts how many missing values (empty cells) are in each column.

### Simple Definition:

**Missing values** are cells with no data. They appear as blank or NaN (Not a Number).

### How It Works:

1. `df.isnull()` = Creates a True/False table (True where values are missing)
2. `.sum()` = Adds up all the True values (counts missing values)

### Example:

**Before:**
```
  order_id      city  product   qty   amount
0      101  Timergara   Laptop    1    80000
1      102         (empty)   Mouse    2     2000
2      103  Timergara (empty)    1     3500
```

**After `df.isnull().sum()`:**
```
order_id    0
city        1
product     1
qty         0
amount      0
```

This shows: 1 missing city, 1 missing product, 0 missing others.

### Why Check For It?

Missing data can break your calculations. You need to know where it is so you can handle it!

---

## DATA CLEANING

Data cleaning is **very important**! Real-world data is messy. We clean it to make sure our analysis is correct.

### What We Clean:

1. Missing values
2. Incorrect data types
3. Text formatting issues
4. Invalid numeric values

---

### CLEAN CITY COLUMN

#### Code:
```python
df["city"] = df["city"].fillna("Unknown")
df["city"] = df["city"].str.strip()
```

#### What Does This Do?

1. Fills missing city values with "Unknown"
2. Removes extra spaces from city names

#### How It Works:

**Step 1: `fillna("Unknown")`**

- `fillna()` = Replace missing values (NaN) with a specified value
- `"Unknown"` = The value to use as replacement

**Example:**
```
Before:  ["Karachi", "", "Lahore", ""]
After:   ["Karachi", "Unknown", "Lahore", "Unknown"]
```

**Step 2: `.str.strip()`**

- `.str` = Access string (text) methods
- `strip()` = Remove spaces from beginning and end

**Example:**
```
Before:  ["  Karachi  ", " Lahore "]
After:   ["Karachi", "Lahore"]
```

#### Why Do It?

- Missing cities become "Unknown" so calculations don't skip them
- Extra spaces cause data matching problems

---

### CLEAN PRODUCT COLUMN

#### Code:
```python
df["product"] = df["product"].fillna("Unknown Product")
df["product"] = df["product"].str.strip()
df["product"] = df["product"].str.title()
```

#### What Does This Do?

1. Fills missing products with "Unknown Product"
2. Removes extra spaces
3. Capitalizes the first letter of each word

#### New Function: `str.title()`

- `title()` = Convert to title case (first letter of each word capitalized)

**Example:**
```
Before:  ["laptop", "MOUSE", "key BOARD"]
After:   ["Laptop", "Mouse", "Key Board"]
```

#### Why Do It?

Consistent formatting makes grouping and counting easier. "laptop" and "Laptop" won't be counted as different products.

---

### CLEAN QUANTITY COLUMN

#### Code:
```python
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
df["qty"] = df["qty"].fillna(1)
df.loc[df["qty"] <= 0, "qty"] = 1
```

#### What Does This Do?

1. Converts quantity to numeric format (handles non-numeric values)
2. Replaces missing quantities with 1
3. Replaces zero or negative quantities with 1

#### New Function: `pd.to_numeric()`

- `to_numeric()` = Convert column to numeric format
- `errors="coerce"` = If a value can't be converted, replace it with NaN

**Example:**
```
Before:  [1, 2, "two", 3, "five"]
After:   [1.0, 2.0, NaN, 3.0, NaN]
```

The text "two" and "five" become NaN because they're not numbers.

#### New Function: `.loc[]` (Indexing)

- `.loc[]` = Select rows based on a condition
- `df["qty"] <= 0` = Condition: quantity is zero or negative
- `= 1` = Replace with 1

**Example:**
```
Before:  [1, 2, -1, 0, 3]
After:   [1, 2, 1, 1, 3]
```

#### Why Do It?

- Quantities should be numbers, not text ("two" should be 2)
- Negative or zero quantities are data entry errors
- Default to 1 is reasonable for missing/invalid data

---

### CLEAN AMOUNT COLUMN

#### Code:
```python
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["amount"] = df["amount"].fillna(0)
df.loc[df["amount"] < 0, "amount"] = 0
```

#### What Does This Do?

1. Converts amount to numeric format
2. Replaces missing amounts with 0
3. Replaces negative amounts with 0

#### How It Works:

Same logic as quantity cleaning, but for monetary amounts.

**Example:**
```
Before:  [100, 200, "not available", -50]
After:   [100, 200, 0, 0]
```

#### Why Do It?

- Amounts must be numbers for calculations
- Negative amounts don't make sense in sales
- 0 is a safe default for missing amounts

---

### CLEAN STATUS COLUMN

#### Code:
```python
df["status"] = df["status"].str.strip()
df["status"] = df["status"].str.title()
```

#### What Does This Do?

1. Removes extra spaces
2. Capitalizes status values

#### Why Do It?

Consistent formatting helps when filtering by status (e.g., "Delivered", "Returned", "Cancelled")

---

## LISTS AND DICTIONARIES

Lists and dictionaries are Python data structures. They store multiple values together.

---

### LISTS

#### Simple Definition:

A **list** is a collection of items in square brackets `[]`. Items are separated by commas.

#### Code:
```python
city_list = df["city"].unique().tolist()
```

#### How It Works:

1. `df["city"]` = Get the city column
2. `.unique()` = Get only unique values (remove duplicates)
3. `.tolist()` = Convert to a Python list

#### Example:

**Data:**
```
cities: ["Karachi", "Lahore", "Karachi", "Peshawar", "Lahore"]
```

**After `unique()`:**
```
cities: ["Karachi", "Lahore", "Peshawar"]
```

**After `tolist()`:**
```python
city_list = ["Karachi", "Lahore", "Peshawar"]
```

#### How to Use a List:

```python
city_list = ["Karachi", "Lahore", "Peshawar"]

print(city_list[0])      # Print first item: Karachi
print(city_list[1])      # Print second item: Lahore
print(len(city_list))    # Print length: 3
```

#### Why Use Lists?

- Store multiple related values
- Use in loops to process each item
- Pass to functions

---

### DICTIONARIES

#### Simple Definition:

A **dictionary** stores key-value pairs. It looks like `{"key": value}`.

#### Code:
```python
orders_by_city_dict = {}
for city in city_list:
    count = len(df[df["city"] == city])
    orders_by_city_dict[city] = count
```

#### How It Works:

1. `orders_by_city_dict = {}` = Create an empty dictionary
2. `for city in city_list:` = Loop through each city (explained below)
3. `count = len(df[df["city"] == city])` = Count orders for that city
4. `orders_by_city_dict[city] = count` = Add to dictionary

#### Example:

**After running the loop:**
```python
orders_by_city_dict = {
    "Karachi": 5,
    "Lahore": 3,
    "Peshawar": 2
}
```

#### How to Use a Dictionary:

```python
print(orders_by_city_dict["Karachi"])     # Print: 5
print(orders_by_city_dict["Lahore"])      # Print: 3

for city, count in orders_by_city_dict.items():
    print(f"{city}: {count}")
```

#### Why Use Dictionaries?

- Store related key-value pairs
- Easy to look up values by key
- Perfect for storing statistics

---

## BASIC METRICS AND IF/ELSE

### Code:
```python
total_orders = len(df)
returned_orders = len(df[df["status"] == "Returned"])
```

### What Does This Do?

Counts total orders and returned orders.

### How It Works:

#### `len(df)`
- `len()` = Count the number of items
- `df` = All rows in the DataFrame
- Result: Total number of orders

#### `len(df[df["status"] == "Returned"])`
- `df["status"] == "Returned"` = Condition: Select rows where status is "Returned"
- This creates a filtered DataFrame with only returned orders
- `len()` = Count how many rows

### Example:

**Data:**
```
  order_id      status
0      101   Delivered
1      102   Returned
2      103   Delivered
3      104   Returned
4      105   Cancelled
```

**Calculations:**
```python
total_orders = len(df)              # Result: 5
returned_orders = len(df[df["status"] == "Returned"])  # Result: 2
```

---

### IF/ELSE STATEMENTS

#### Simple Definition:

An **if/else statement** makes decisions in code. It says: "If this is true, do this. Otherwise, do that."

#### Code:
```python
if total_orders > 0:
    return_rate = (returned_orders / total_orders) * 100
    print(f"Return Rate: {return_rate:.2f}%")
else:
    print("No orders to calculate return rate")
```

#### How It Works:

1. `if total_orders > 0:` = Check if total_orders is greater than 0
2. If TRUE: Execute the indented code below `if`
3. `else:` = If FALSE: Execute the indented code below `else`

#### Why Use It?

If there are no orders, we can't divide (would cause an error). The if/else prevents this.

#### Example:

**Scenario 1: total_orders = 10**
```
Condition: 10 > 0?  → TRUE
Action: Calculate and print return rate
```

**Scenario 2: total_orders = 0**
```
Condition: 0 > 0?  → FALSE
Action: Print error message
```

#### Common If/Else Patterns:

```python
# Simple if
if age >= 18:
    print("Adult")

# If/else
if age >= 18:
    print("Adult")
else:
    print("Minor")

# If/elif/else
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")

# Multiple conditions
if age >= 18 and has_license:
    print("Can drive")
```

---

## FOR LOOPS

### Simple Definition:

A **for loop** repeats code for each item in a collection.

### Code:
```python
for city in city_list:
    print(f"City: {city}")
```

### How It Works:

1. `for city in city_list:` = Loop through each item in city_list
2. `city` = Variable that holds the current item
3. Code below is executed once for each item

### Example:

**city_list:** `["Karachi", "Lahore", "Peshawar"]`

**Execution:**

```
Iteration 1: city = "Karachi"    → Print: City: Karachi
Iteration 2: city = "Lahore"     → Print: City: Lahore
Iteration 3: city = "Peshawar"   → Print: City: Peshawar
```

**Output:**
```
City: Karachi
City: Lahore
City: Peshawar
```

### Common Loop Patterns:

#### Loop Through List:
```python
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)
```

#### Loop Through Dictionary:
```python
orders = {"Karachi": 5, "Lahore": 3}
for city, count in orders.items():
    print(f"{city}: {count} orders")
```

#### Loop With Range:
```python
for i in range(5):  # i goes from 0 to 4
    print(i)
```

#### Loop With Index:
```python
cities = ["Karachi", "Lahore", "Peshawar"]
for i, city in enumerate(cities):
    print(f"{i}: {city}")
```

### Why Use Loops?

- Avoid repeating code
- Process multiple items automatically
- Makes code shorter and cleaner

---

## ANALYSIS 1: ORDERS PER CITY (GROUPBY)

### Simple Definition:

**groupby()** groups rows with the same value in a column, then performs calculations on each group.

### Code:
```python
orders_per_city = df.groupby("city").size()
```

### How It Works:

1. `df.groupby("city")` = Group rows by city column
2. `.size()` = Count rows in each group

### Example:

**Data:**
```
  order_id      city
0      101  Karachi
1      102  Lahore
2      103  Karachi
3      104  Peshawar
4      105  Lahore
```

**After `groupby("city").size()`:**
```
city
Karachi      2
Lahore       2
Peshawar     1
Name: size, dtype: int64
```

### How to Use the Result:

```python
orders_per_city = df.groupby("city").size()

# Print all results
print(orders_per_city)

# Loop through results
for city, count in orders_per_city.items():
    print(f"{city}: {count}")

# Access single city
print(orders_per_city["Karachi"])  # Print: 2
```

### Other groupby() Examples:

```python
# Sum amounts by city
revenue_by_city = df.groupby("city")["amount"].sum()

# Average amount by city
avg_by_city = df.groupby("city")["amount"].mean()

# Count by status
status_counts = df.groupby("status").size()

# Multiple columns
by_city_status = df.groupby(["city", "status"]).size()
```

### Why Use groupby()?

- Aggregate data by categories
- Calculate statistics for groups
- Find patterns in data

---

## ANALYSIS 2: RETURN RATE

### Formula:
```
Return Rate = (Returned Orders / Total Orders) × 100
```

### Code:
```python
if total_orders > 0:
    return_rate = (returned_orders / total_orders) * 100
    print(f"Return Rate: {return_rate:.2f}%")
else:
    print("No orders to calculate return rate")
```

### Step-by-Step:

**Step 1: Count total orders**
```python
total_orders = len(df)  # Example: 20
```

**Step 2: Count returned orders**
```python
returned_orders = len(df[df["status"] == "Returned"])  # Example: 2
```

**Step 3: Calculate percentage**
```python
return_rate = (2 / 20) * 100  # = 10%
```

**Step 4: Display with 2 decimal places**
```python
print(f"Return Rate: {return_rate:.2f}%")  # Prints: Return Rate: 10.00%
```

### Example Calculation:

**Scenario:** 100 orders, 10 returned
```
Return Rate = (10 / 100) × 100 = 10%
```

**Scenario:** 50 orders, 5 returned
```
Return Rate = (5 / 50) × 100 = 10%
```

### Why Calculate It?

This metric shows what percentage of customers are returning products. High return rates might indicate quality issues.

---

## ANALYSIS 3: CANCELLATION RATE

### Formula:
```
Cancellation Rate = (Cancelled Orders / Total Orders) × 100
```

### Code:
```python
if total_orders > 0:
    cancellation_rate = (cancelled_orders / total_orders) * 100
    print(f"Cancellation Rate: {cancellation_rate:.2f}%")
else:
    print("No orders to calculate cancellation rate")
```

### How It Works:

Same as return rate, but counts cancelled orders instead.

### Step-by-Step:

**Step 1: Count cancelled orders**
```python
cancelled_orders = len(df[df["status"] == "Cancelled"])  # Example: 3
```

**Step 2: Calculate percentage**
```python
cancellation_rate = (3 / 20) * 100  # = 15%
```

### Example Calculation:

**Scenario:** 100 orders, 15 cancelled
```
Cancellation Rate = (15 / 100) × 100 = 15%
```

### Why Calculate It?

This metric shows what percentage of customers cancel their orders. High cancellation rates might indicate pricing or availability issues.

---

## ANALYSIS 4: DELIVERED REVENUE

### Formula:
```
Total Revenue = Sum of Amount for Delivered Orders
```

### Code:
```python
delivered_df = df[df["status"] == "Delivered"]
total_delivered_revenue = delivered_df["amount"].sum()
print(f"Total Delivered Revenue: {total_delivered_revenue:,.0f}")
```

### How It Works:

**Step 1: Filter to get only delivered orders**
```python
delivered_df = df[df["status"] == "Delivered"]
```

This creates a new DataFrame with only rows where status is "Delivered".

**Example:**
```
Before filtering:
  order_id      status    amount
0      101   Delivered     80000
1      102   Returned       2000
2      103   Delivered      3500
3      104   Cancelled      45000

After filtering:
  order_id      status    amount
0      101   Delivered     80000
2      103   Delivered      3500
```

**Step 2: Sum the amount column**
```python
total_delivered_revenue = delivered_df["amount"].sum()
```

This adds up all the amounts: 80000 + 3500 = 83500

**Step 3: Format with commas**
```python
print(f"Total Delivered Revenue: {total_delivered_revenue:,.0f}")
```

The `:,.0f` formats the number with commas and no decimals.
- `,` = Add comma separators
- `0` = Show 0 decimal places
- `f` = Format as float

### Example:
```
1000000 → Displays as: 1,000,000
```

### Why Only Delivered Orders?

We only count revenue from successfully delivered orders because:
- Returned orders = Customer gets refund
- Cancelled orders = No payment received
- Pending orders = Payment not completed yet

Only delivered orders generate confirmed revenue!

---

## USER INPUT VALIDATION

Input validation prevents the program from crashing when users enter invalid data.

### Code:
```python
while True:
    city_input = input("Enter customer city: ").strip()
    if city_input == "":
        print("❌ City cannot be empty. Please try again.")
    else:
        city_input = city_input.title()
        print(f"✓ City accepted: {city_input}")
        break
```

### How It Works:

#### `while True:`
- Creates an infinite loop
- Loop continues until `break` is executed
- Used for validation loops

#### `input()` function
- Displays prompt to user
- Waits for user to type and press Enter
- Returns the user's input as text

**Example:**
```python
name = input("What is your name? ")  # User types: John
# name now contains: "John"
```

#### `.strip()` method
- Removes spaces from beginning and end
- Prevents issues with accidental spaces

**Example:**
```
"  Karachi  ".strip() → "Karachi"
```

#### `if/else` validation
- Check if input is valid
- If not valid: Show error, loop again
- If valid: Accept input, break from loop

### Validation for Quantity (Different Type):

```python
while True:
    try:
        qty_input = int(input("Enter quantity: "))
        if qty_input <= 0:
            print("❌ Quantity must be positive. Please try again.")
        else:
            print(f"✓ Quantity accepted: {qty_input}")
            break
    except ValueError:
        print("❌ Please enter a valid number for quantity.")
```

#### New Concepts:

**`int()` function**
- Converts text to integer
- Example: `int("5")` → 5

**`try/except` block**
- Try: Execute code that might have an error
- Except: If error occurs, execute this code instead
- Prevents program crash on invalid input

**Example:**
```
User enters: "five"
int("five")  → Error!
Except catches error → Print message, loop again

User enters: "5"
int("5")  → 5 (success)
Validation passes
```

### Validation for Amount (Decimal Numbers):

```python
while True:
    try:
        amount_input = float(input("Enter amount: "))
        if amount_input < 0:
            print("❌ Amount cannot be negative. Please try again.")
        else:
            print(f"✓ Amount accepted: {amount_input:,.2f}")
            break
    except ValueError:
        print("❌ Please enter a valid number for amount.")
```

**`float()` function**
- Converts text to decimal number
- Example: `float("5.50")` → 5.5

### Why Validate Input?

- Prevent program crashes
- Ensure data quality
- Give users helpful error messages
- Improve user experience

---

## FINAL SUMMARY

### Code:
```python
print("QUESTION 1: How many orders come from each city?")
orders_per_city_final = df.groupby("city").size()
for city, count in orders_per_city_final.items():
    print(f"  {city}: {count} order(s)")
```

This section answers all four business questions using the cleaned and validated data.

### Why Summarize?

- Shows final results clearly
- Answers the original business questions
- Easy to present to stakeholders
- Demonstrates the value of data analysis

---

## SUMMARY OF PANDAS OPERATIONS

| Operation | Purpose | Example |
|-----------|---------|---------|
| `pd.read_csv()` | Load CSV file | `df = pd.read_csv("file.csv")` |
| `df.head()` | Show first rows | `df.head()` |
| `df.info()` | Show structure | `df.info()` |
| `df.describe()` | Show statistics | `df.describe()` |
| `df.isnull()` | Find missing values | `df.isnull().sum()` |
| `df.fillna()` | Replace missing values | `df.fillna(0)` |
| `pd.to_numeric()` | Convert to number | `pd.to_numeric(df["qty"])` |
| `df.str.strip()` | Remove spaces | `df["city"].str.strip()` |
| `df.str.title()` | Capitalize words | `df["product"].str.title()` |
| `df[condition]` | Filter rows | `df[df["status"] == "Delivered"]` |
| `df.groupby()` | Group and aggregate | `df.groupby("city").size()` |
| `df.sort_values()` | Sort data | `df.sort_values("amount")` |
| `df["col"].sum()` | Sum column | `df["amount"].sum()` |
| `df["col"].mean()` | Average column | `df["amount"].mean()` |

---

## SUMMARY OF PYTHON CONCEPTS

| Concept | Purpose | Example |
|---------|---------|---------|
| Variable | Store data | `name = "Ahmed"` |
| List | Store multiple items | `cities = ["Karachi", "Lahore"]` |
| Dictionary | Store key-value pairs | `orders = {"Karachi": 5}` |
| If/Else | Make decisions | `if score > 50: print("Pass")` |
| For Loop | Repeat code | `for city in cities: print(city)` |
| While Loop | Repeat with condition | `while True: ...` |
| Input Validation | Ensure valid data | `if len(name) > 0: ...` |
| Try/Except | Handle errors | `try: int(x) except: ...` |

---

## TIPS FOR YOUR PROJECT DEMONSTRATION

When explaining your project to your teacher:

1. **Start with the problem:** "I analyzed online shop orders to answer 4 business questions"

2. **Explain data loading:** "I read the CSV file using `pd.read_csv()`"

3. **Emphasize cleaning:** "Real data is messy. I handled missing values, fixed data types, and formatted text"

4. **Show analysis:** "I used `groupby()` to group data, calculated percentages, and filtered results"

5. **Highlight validation:** "My program validates user input to prevent crashes"

6. **Present results:** "These are the 4 answers to our business questions"

---

**Good luck! You now understand every part of this program! 🎓**
