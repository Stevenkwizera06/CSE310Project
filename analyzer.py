"""
analyzer.py
Contains data analysis functions for the population dataset records.
"""

def search_country(records, search_term):
    """
    Searches for countries matching the search term (case-insensitive, partial match).

    Parameters:
    records (list): List of PopulationRecord objects.
    search_term (str): The search term to match against country names.

    Returns:
    list: A list of matching PopulationRecord objects.
    """
    results = []
    # Clean the search term
    term = search_term.strip().lower()
    
    for r in records:
        if term in r.country.lower():
            results.append(r)
            
    return results

def highest_population(records):
    """
    Finds the country record with the highest population.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    PopulationRecord: The record with the highest population, or None if empty.
    """
    if not records:
        return None
        
    highest = records[0]
    for r in records:
        if r.population > highest.population:
            highest = r
            
    return highest

def lowest_population(records):
    """
    Finds the country record with the lowest population.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    PopulationRecord: The record with the lowest population, or None if empty.
    """
    if not records:
        return None
        
    lowest = records[0]
    for r in records:
        if r.population < lowest.population:
            lowest = r
            
    return lowest

def average_population(records):
    """
    Calculates the average population of all records.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    float: The average population, or 0.0 if empty.
    """
    if not records:
        return 0.0
        
    total = 0
    for r in records:
        total += r.population
        
    return total / len(records)

def filter_continent(records, continent):
    """
    Filters country records by a specific continent (case-insensitive).

    Parameters:
    records (list): List of PopulationRecord objects.
    continent (str): The continent name to filter by.

    Returns:
    list: A list of PopulationRecord objects belonging to the continent.
    """
    results = []
    continent_name = continent.strip().lower()
    
    for r in records:
        if r.continent.lower() == continent_name:
            results.append(r)
            
    return results

def sort_population(records):
    """
    Sorts countries by population in descending order.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    list: A new sorted list of PopulationRecord objects.
    """
    # Simple sort using a custom key (descending population)
    return sorted(records, key=lambda x: x.population, reverse=True)

def show_statistics(records):
    """
    Calculates and displays summary statistics for the dataset.

    Parameters:
    records (list): List of PopulationRecord objects.
    """
    if not records:
        print("No statistics available. The dataset is empty.")
        return
        
    total_countries = len(records)
    avg_pop = average_population(records)
    highest = highest_population(records)
    lowest = lowest_population(records)
    
    # Calculate average growth rate
    total_growth = 0.0
    for r in records:
        total_growth += r.growth_rate
    avg_growth = total_growth / total_countries
    
    print("\n" + "=" * 40)
    print("        WORLD POPULATION STATISTICS        ")
    print("=" * 40)
    print(f"Total Countries Analyzed: {total_countries}")
    print(f"Average Population:       {avg_pop:,.2f}")
    if highest:
        print(f"Highest Population:       {highest.population:,} ({highest.country})")
    if lowest:
        print(f"Lowest Population:        {lowest.population:,} ({lowest.country})")
    print(f"Average Growth Rate:      {avg_growth:.4f}%")
    print("=" * 40 + "\n")

def average_growth_rate_by_continent(records):
    """
    Calculates the average growth rate for each continent in the dataset.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    dict: A dictionary mapping continent names to their average growth rate.
    """
    continent_growth = {}
    continent_counts = {}
    
    for r in records:
        continent = r.continent
        continent_growth[continent] = continent_growth.get(continent, 0.0) + r.growth_rate
        continent_counts[continent] = continent_counts.get(continent, 0) + 1
        
    averages = {}
    for continent, total_growth in continent_growth.items():
        averages[continent] = total_growth / continent_counts[continent]
        
    return averages

def population_concentration(records):
    """
    Calculates the total population and the percentage of the population
    held by the top 10 most populated countries in the dataset.

    Parameters:
    records (list): List of PopulationRecord objects.

    Returns:
    tuple: (top_10_pop, total_pop, percentage)
    """
    sorted_records = sorted(records, key=lambda x: x.population, reverse=True)
    total_pop = sum(r.population for r in records)
    top_10_pop = sum(r.population for r in sorted_records[:10])
    
    percentage = (top_10_pop / total_pop) * 100 if total_pop > 0 else 0.0
    return top_10_pop, total_pop, percentage
