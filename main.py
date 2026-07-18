"""
main.py
Main entry point for the World Population Data Analyzer application.
Provides a console-based user interface to interact with population data.
"""

import os
from data_loader import load_data
import analyzer

def display_menu():
    """
    Displays the console menu options to the user.
    """
    print("\n" + "=" * 45)
    print("      WORLD POPULATION DATA ANALYZER MENU      ")
    print("=" * 45)
    print("1. Display all countries")
    print("2. Search by country")
    print("3. Show highest population")
    print("4. Show lowest population")
    print("5. Calculate average population")
    print("6. Filter by continent")
    print("7. Sort countries by population")
    print("8. Display top 10 populated countries")
    print("9. Display statistics")
    print("10. Answer custom analysis questions")
    print("11. Exit")
    print("=" * 45)

def main():
    """
    Main function that runs the program loop, loads the data,
    and dispatches user choices to the analyzer module.
    """
    # Define file path
    csv_file = "world_population.csv"
    
    print("Initializing World Population Data Analyzer...")
    # Load population records
    records = load_data(csv_file)
    
    # Error handling: check if records loaded successfully
    if not records:
        print("\nError: Could not start the application because no data was loaded.")
        print(f"Please make sure '{csv_file}' is in the same directory as main.py.")
        input("\nPress Enter to exit...")
        return

    # Program loop
    while True:
        display_menu()
        choice = input("Enter your choice (1-10): ").strip()
        
        if choice == '1':
            print("\n--- All Countries ---")
            print(f"{'Country':<25} | {'Population':<15} | {'Continent':<15} | {'Growth Rate':<12} | {'Year':<6}")
            print("-" * 80)
            for r in records:
                # Using formatting to print clean columns
                print(f"{r.country:<25} | {r.population:<15,} | {r.continent:<15} | {r.growth_rate:<11.2f}% | {r.year:<6}")
            print("-" * 80)
            print(f"Total shown: {len(records)} countries.")
            
        elif choice == '2':
            search_term = input("\nEnter country name to search: ")
            results = analyzer.search_country(records, search_term)
            if not results:
                print(f"\nNo countries found matching '{search_term}'.")
            else:
                print(f"\nFound {len(results)} matching country/countries:")
                print("-" * 35)
                for r in results:
                    r.display()
                    
        elif choice == '3':
            highest = analyzer.highest_population(records)
            if highest:
                print("\n--- Country with Highest Population ---")
                highest.display()
            else:
                print("No records available.")
                
        elif choice == '4':
            lowest = analyzer.lowest_population(records)
            if lowest:
                print("\n--- Country with Lowest Population ---")
                lowest.display()
            else:
                print("No records available.")
                
        elif choice == '5':
            avg = analyzer.average_population(records)
            print(f"\nAverage Population: {avg:,.2f}")
            
        elif choice == '6':
            continent = input("\nEnter continent name (e.g. Asia, Europe, Africa, North America, South America, Oceania): ")
            results = analyzer.filter_continent(records, continent)
            if not results:
                print(f"\nNo countries found in continent '{continent}'.")
            else:
                print(f"\n--- Countries in {continent.title()} ({len(results)} total) ---")
                print(f"{'Country':<25} | {'Population':<15} | {'Growth Rate':<12}")
                print("-" * 60)
                for r in results:
                    print(f"{r.country:<25} | {r.population:<15,} | {r.growth_rate:<11.2f}%")
                print("-" * 60)
                
        elif choice == '7':
            sorted_records = analyzer.sort_population(records)
            print("\n--- Countries Sorted by Population (Highest to Lowest) ---")
            print(f"{'Country':<25} | {'Population':<15}")
            print("-" * 45)
            for r in sorted_records:
                print(f"{r.country:<25} | {r.population:<15,}")
            print("-" * 45)
            
        elif choice == '8':
            sorted_records = analyzer.sort_population(records)
            top_10 = sorted_records[:10]
            print("\n--- Top 10 Most Populated Countries ---")
            print(f"{'Rank':<5} | {'Country':<25} | {'Population':<15}")
            print("-" * 55)
            for i, r in enumerate(top_10, 1):
                print(f"{i:<5} | {r.country:<25} | {r.population:<15,}")
            print("-" * 55)
            
        elif choice == '9':
            analyzer.show_statistics(records)
            
        elif choice == '10':
            print("\n" + "=" * 55)
            print("        CUSTOM DATA ANALYSIS QUESTIONS & ANSWERS        ")
            print("=" * 55)
            
            # Question 1
            print("\n[QUESTION 1] Which continent has the highest average population growth rate?")
            print("-" * 55)
            avg_growth = analyzer.average_growth_rate_by_continent(records)
            highest_growth_continent = max(avg_growth, key=avg_growth.get)
            
            print(f"{'Continent':<20} | {'Average Growth Rate':<20}")
            print("-" * 55)
            for continent, growth in sorted(avg_growth.items(), key=lambda x: x[1], reverse=True):
                print(f"{continent:<20} | {growth:<19.4f}%")
            print("-" * 55)
            print(f"ANSWER: {highest_growth_continent} has the highest average population growth rate")
            print(f"at {avg_growth[highest_growth_continent]:.4f}%.")
            
            # Question 2
            print("\n[QUESTION 2] What proportion of the world's population (in this dataset)")
            print("resides in the top 10 most populated countries?")
            print("-" * 55)
            top_10_pop, total_pop, percentage = analyzer.population_concentration(records)
            print(f"Top 10 Countries Population: {top_10_pop:,}")
            print(f"Total Dataset Population:    {total_pop:,}")
            print(f"Population Concentration:    {percentage:.2f}%")
            print("-" * 55)
            print(f"ANSWER: The top 10 most populated countries account for {percentage:.2f}%")
            print("of the total population in this dataset. This suggests a very high")
            print("concentration of population in just a few nations (approx. 17.5% of countries).")
            print("=" * 55)
            
        elif choice == '11':
            print("\nThank you for using World Population Data Analyzer. Goodbye!")
            break
            
        else:
            print("\nError: Invalid menu choice. Please enter a number between 1 and 11.")
            
        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()
