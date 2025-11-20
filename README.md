# 🎬 Movie Box Office Data Fetcher

## 🌟 Overview
This Python script is designed to efficiently **fetch box office gross and release year data** for a list of movie titles. It uses the **OMDb API** to retrieve information and leverages the powerful **Pandas library** for data manipulation, cleaning, and integration.

This project demonstrates proficiency in essential data processing and API interaction skills.

---

## 🛠️ Python Skills Highlighted

Employers reviewing this project will see strong capabilities in the following areas:

### **1. Data Manipulation and Analysis (Pandas)**
* **Data Loading:** Reading data from a external **CSV file** into a Pandas **DataFrame** (`pd.read_csv`).
* **Vectorized Operations:** Applying a custom function (`get_box_office`) to an entire DataFrame column using the **`.apply()`** method for efficient, row-wise processing.
* **Data Integration:** Adding new columns (`box_office`, `Year`) to the DataFrame from the results returned by the applied function.
* **Data Cleaning:** Using `pd.to_numeric` with `errors='coerce'` to safely convert a column to a numeric data type, handling any non-numeric values by replacing them with `NaN`.
* **Series Management:** Returning a `pd.Series` object from the custom function to easily assign multiple values back to multiple DataFrame columns simultaneously.

### **2. API Interaction (Requests)**
* **HTTP GET Requests:** Utilizing the `requests` library to communicate with an external **REST API** (OMDb).
* **Dynamic URL Construction:** Building the API request URL using **f-strings** to dynamically insert the movie title and API key.
* **JSON Handling:** Parsing the API's JSON response into a Python dictionary using `.json()`.
* **Error Handling:** Implementing logic to check the API response for success (`res['Response'] == 'True'`) and safely retrieve data using `.get()` to handle missing keys, preventing script crashes.

### **3. Core Python**
* **Functions:** Defining and using a clear, modular function (`get_box_office`) to encapsulate the API call logic.
* **f-Strings:** Using modern **f-string formatting** for clear and concise string and URL construction.
* **Conditional Logic:** Employing `if/else` statements for flow control and robust data checking.
* **Standard Library:** Importing and utilizing essential libraries (`pandas`, `requests`).

---

## 🚀 How to Run the Script

### **Prerequisites**
1.  **Python 3.x**
2.  The following libraries:
    * `pandas`
    * `requests`


pip install pandas requests

Setup
OMDb API Key: Get a free API key from the OMDb website.

Input Data: Ensure you have a CSV file named movies.csv in the same directory as the script. This CSV must contain a column named title with the movie names you want to look up.

Execution
Replace the placeholder API key in the script:

Python

API_KEY = 'YOUR_API_KEY_HERE' 
Run the script from your terminal:

Bash

python your_script_name.py

Output
The script will print the resulting DataFrame to the console, showing the original movie titles along with the fetched release year and domestic box office gross (USA only).

--------USA domastic only--------
           title  Year   box_office
0    Movie Title 1  2019   $123,456,789
1    Movie Title 2  2021            N/A
2    Movie Title 3  2005  $54,321,000
...
