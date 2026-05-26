import os
import requests
from config import FMP_API_KEY

# TODO Simple API call from FMP
# TODO Analyze output for database schema setup
# TODO Refactor code

# Define Fields
IS_FIELDS = ['date','symbol','fiscalYear','revenue','costOfRevenue','grossProfit','ebitda',
             'ebit','depreciationAndAmortization','interestExpense','operatingIncome','netIncome','incomeTaxExpense']

# Setup FMP url - Income statement endpoint
BASE_URL = "https://financialmodelingprep.com/stable/"
ticker = str(input("Enter the ticker symbol: ")).upper()

IS_url = f"{BASE_URL}income-statement?symbol={ticker}&apikey={FMP_API_KEY}"
income_data = requests.get(IS_url).json() # saves the json data into an income_data variable


print(f"Revenue: ${income_data[0]['revenue']:,.2f}") # income_data[0] returns the data for the most recent year

# Income Statement Fields
"""
create an empty list to hold all cleaned records

for each year's record in income_data:
    create an empty dict for this year's cleaned data
    
    for each field name in IS_FIELDS:
        grab the value from the record using that field name as the key
        add that key-value pair into your cleaned dict
    
    add the completed cleaned dict into your results list
"""
IS_records = []

for record in income_data:
    income_record = {}
    for field in IS_FIELDS:
        income_record[field] = record[field]
    IS_records.append(income_record)

print(IS_records[0])



# Balance Sheet Fields

# Cash Flow Statement Fields