"""
data_loader.py
Handles reading and parsing the world population dataset from a CSV file.
"""

import csv
import os
from models import PopulationRecord

def load_data(file_path):
    """
    Reads a CSV file containing world population data and returns a list of
    PopulationRecord objects.

    Parameters:
    file_path (str): The path to the CSV file to load.

    Returns:
    list: A list of PopulationRecord objects, or an empty list if loading fails.
    """
    records = []
    
    # Check if the file exists
    if not os.path.exists(file_path):
        print(f"Error: The data file '{file_path}' was not found.")
        print("Please ensure the CSV file is in the correct directory.")
        return records

    try:
        with open(file_path, mode='r', encoding='utf-8') as file:
            # Using csv.DictReader to easily parse headers
            reader = csv.DictReader(file)
            
            for row in reader:
                try:
                    # Parse data with simple conversions
                    country = row['Country'].strip()
                    population = int(row['Population'].strip())
                    continent = row['Continent'].strip()
                    growth_rate = float(row['Growth Rate'].strip())
                    year = int(row['Year'].strip())
                    
                    # Create custom object and add to list
                    record = PopulationRecord(country, population, continent, growth_rate, year)
                    records.append(record)
                except (KeyError, ValueError) as parse_error:
                    # Skip problematic rows and print a warning
                    print(f"Warning: Skipping a row with invalid or missing data. Error: {parse_error}")
                    
        print(f"Successfully loaded {len(records)} population records.")
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
        
    return records
