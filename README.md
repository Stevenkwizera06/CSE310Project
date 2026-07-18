# Overview

The **World Population Data Analyzer** is a Python console application developed as part of the CSE 310 Applied Programming course at BYU-Idaho. The application loads world population data from a CSV file, parses the records into custom `PopulationRecord` objects, and allows the user to run various data analysis queries through an interactive terminal-based menu.

This project demonstrates core programming concepts such as:
- **Object-Oriented Programming (OOP)**: Structuring records as custom objects to encapsulate data and behavior.
- **File Input/Output**: Reading and validation parsing of raw CSV records.
- **Exception Handling**: Gracefully resolving missing files, malformed records, and invalid terminal selections.
- **Data Structures and Algorithms**: Sorting, filtering, searching, and aggregating data without relying on external libraries.

[Watch the World Population Data Analyzer Demo Video](https://youtube.com) (Placeholder for your 4-5 minute demo with your talking head/face showing)

---

# Data Analysis Demonstration

The analysis is performed on the `world_population.csv` dataset, which contains 2023 population data, growth rates, continent names, and reference years for a representative set of countries.

To satisfy the module requirements, the application has been designed to programmatically answer the following two research questions:

### Question 1: Which continent has the highest average population growth rate, and how does it compare to other continents?
- **Analysis Approach**: The application aggregates the country-level growth rates by continent, tracks the country counts, and computes the arithmetic mean growth rate for each continent.
- **Findings**: 
  - **Africa** has the highest average growth rate in the dataset at **2.1859%**.
  - Other continents in descending order of growth rate:
    - *Oceania*: 0.9750%
    - *Asia*: 0.9635%
    - *South America*: 0.5620%
    - *North America*: 0.7000%
    - *Europe*: -0.1118% (exhibiting negative growth/population decline).
- **Justification**: This indicates a massive demographic shift where developing regions in Africa are growing rapidly, while European nations are seeing a net reduction in population.

### Question 2: What proportion of the world's population (in this dataset) resides in the top 10 most populated countries, and what does this suggest about population concentration?
- **Analysis Approach**: The application sorts all countries by population size in descending order, calculates the sum of the populations of the top 10 countries, and divides it by the total population across all countries in the dataset.
- **Findings**:
  - **Top 10 Countries Population**: 4,683,254,142
  - **Total Dataset Population**: 7,725,230,126
  - **Population Concentration**: **60.62%** of the population in the dataset lives in the top 10 most populated countries (primarily led by India and China).
- **Justification**: Since the dataset consists of 57 countries, the top 10 represent approximately **17.5%** of the countries. Having **60.62%** of the total population concentrated in just 17.5% of the countries shows an extremely high concentration of global population in a small number of geographic powerhouses.

---

# Development Environment

The following tools and environment configurations were used to develop this software:
*   **Operating System**: Windows 11 / Windows Server
*   **IDE**: Visual Studio Code
*   **Compiler/Runtime**: Python 3.10+
*   **Standard Libraries Used**:
    *   `csv`: For reading and parsing data from `world_population.csv`.
    *   `os`: For path operations and file existence validation.

No external packages (like `pandas` or `numpy`) were utilized. This approach was chosen to reinforce raw algorithmic reasoning, custom OOP modeling, and memory management using Python's built-in data types.

---

# Useful Websites

The following resources were instrumental in learning the concepts and writing this software:
*   [Python CSV Library Documentation](https://docs.python.org/3/library/csv.html) - Guided the implementation of the CSV parsing logic.
*   [Python Data Structures Guide](https://docs.python.org/3/tutorial/datastructures.html) - Assisted in choosing optimal list sorting methods and dictionary aggregation patterns.
*   [W3Schools Python Tutorial](https://www.w3schools.com/python/) - Quick lookup for formatting numbers and HSL-style separation operations.
*   [GeeksforGeeks Python String Formatting](https://www.geeksforgeeks.org/python-string-format-method/) - Used to build the neat aligned CLI table structures.

---

# Future Work

To improve and scale the application in the future, the following tasks are planned:
*   **Data Visualization**: Add text-based charts (like ASCII bar charts) or integrate `matplotlib` to plot growth rates by continent.
*   **Data Exporting**: Enable saving custom query results (e.g., countries on a selected continent) into a new CSV or JSON file.
*   **Database Integration**: Connect the data loader to an SQLite database or cloud Firestore database instead of parsing a flat CSV file.
*   **Real-time Web API**: Interface with a public Web API (like REST Countries API) to fetch live population numbers instead of a static 2023 dataset.
