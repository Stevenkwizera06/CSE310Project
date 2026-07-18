"""
models.py
Defines the models used in the World Population Data Analyzer project.
This file contains the PopulationRecord class which represents the data
structure for a single country's population record.
"""

class PopulationRecord:
    """
    Represents a single country's population record for a specific year.
    """

    def __init__(self, country, population, continent, growth_rate, year):
        """
        Initializes a new PopulationRecord instance.

        Parameters:
        country (str): The name of the country.
        population (int): The population count.
        continent (str): The continent where the country is located.
        growth_rate (float): The population growth rate (in percentage).
        year (int): The reference year for the data.
        """
        self.country = country
        self.population = population
        self.continent = continent
        self.growth_rate = growth_rate
        self.year = year

    def display(self):
        """
        Prints the population record details in a clean, user-friendly format.
        """
        print(f"Country:     {self.country}")
        print(f"Population:  {self.population:,}")
        print(f"Continent:   {self.continent}")
        print(f"Growth Rate: {self.growth_rate:.2f}%")
        print(f"Year:        {self.year}")
        print("-" * 30)

    def to_dictionary(self):
        """
        Converts the PopulationRecord object into a standard dictionary.

        Returns:
        dict: A dictionary representation of the population record.
        """
        return {
            "country": self.country,
            "population": self.population,
            "continent": self.continent,
            "growth_rate": self.growth_rate,
            "year": self.year
        }
