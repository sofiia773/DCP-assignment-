# DCP-assignment-

# Description of the project

Daily Drink Tracker is a Python project where I collect and analyse my daily drink consumption.

I record the date, time, drink type, location, mood, energy level and taste rating for each drink.

The aim of this project is to understand my drinking habits, find out which drinks I choose most often and explore possible relationships between drink choices and energy levels.

I used Python, pandas, SQLite, SQL and matplotlib to store, analyse and visualise the data.



## Data Dictionary

| Column | Type | Units / Values | How I record it |
|--------|------|----------------|-----------------|
| date | Date | DD-MM-YYYY | The date I had a drink |
| time | Time | HH:MM| The time I start drinking |
| drink_type | Category | coffee/tea/soft drink | The drink I choose |
| location | Category | homу/university/cafe/other | Where I drink it |
| mood | Category | happy/neutral/sad | My mood after drinking |
| energy | Integer rating | 1–5 | My energy after drinking |
| taste_rating | Integer rating | 1–5 | My rating of the drink's taste after finishing it |



# Instructions for use

1. Download the project files from GitHub
2. Open the project folder in VS Code
3. Make sure Python is installed
4. Install the required libraries
5. Run the program
6. The program checks the CSV file and saves the data to SQLite
7. Choose an option from the menu
8. Enter 0 to exit



# How it works

First, the program reads the data from `drinks.csv` using pandas.

It checks for invalid dates, missing values and ratings outside the range of 1 to 5.

If the data contains errors, the program stops.

If the data is correct, it is saved into an SQLite database called `drinks.db`.

I use SQL queries to count drinks, calculate average taste ratings and compare drinks by location.

I also use pandas to calculate average energy levels.

I created three charts using matplotlib:

- Number of Drinks by Type
- Average Energy Level by Drink Type
- Average Energy Level by Date

I also created an interactive menu using `while`, `if`, `elif` and `input()`.

The menu has these options:
```text
1. Show all drinks
2. Number of drinks by type
3. Average taste rating
4. Most popular drink by location
5. Average energy by drink type
6. Show charts
0. Exit
```
The menu continues running until the user enters 0.



# Findings

I collected 102 drink records

## 1. Which drink do I have most often?

Coffee was my most common drink, with 57 records.

Tea was second, with 30 records.

I also recorded 11 Diet Cokes, 2 Clubs and 2 Hot Chocolates.

## 2. Which drinks have the highest average taste rating?

Hot Chocolate and Diet Coke had the highest average taste rating of 5.00.

Tea had an average taste rating of 4.87.

Coffee had 4.72 and Club had 4.50.

## 3. Which drinks do I choose most often in different locations?

Coffee was my most common drink at home, with 46 records.

Coffee was also the most common drink in cafes, with 7 records.

Tea was the most common drink at university, with 4 records, and at work, with 2 records.

## 4. What is my average energy level for each drink type?

Club had the highest average energy level of 4.00.

Diet Coke had an average of 3.73.

Tea and Hot Chocolate both had an average of 3.50.

Coffee had an average of 3.33.

## 5. How does my average energy level change over time?

I created a line chart to show my average energy level on different dates.

This chart helps me see how my energy levels changed during the data collection period.

Club and Hot Chocolate only had two records each, so their averages may not be very representative.

The results also do not prove that a drink directly changes my energy level.



# List of files in the project

| File | Description | Source |
|---|---|---|
| main.py | Main Python program with data validation, SQL queries, pandas analysis, charts and interactive menu | My project code |
| drinks.csv | My collected drink records | Collected by me |
| drinks.db | SQLite database | Generated using Python |
| drinks_chart.png | Chart showing the number of drinks by type | Created using matplotlib |
| energy_chart.png | Chart showing average energy by drink type | Created using matplotlib |
| daily_energy_chart.png | Chart showing average energy by date | Created using matplotlib |
| README.md | Project documentation | Written for this project |



# What I learned

During this assignment, I learned how to work with CSV files using pandas and how to store data in an SQLite database.

I practised SQL queries using COUNT, AVG, GROUP BY and ORDER BY.

I also learned how to create charts using matplotlib and how to make a simple interactive menu using while loops and if statements.

I learned that it is important to check data before analysing it.

Another thing I noticed was that I recorded coffee much more often than other drinks. This means some comparisons are based on very small amounts of data.

Overall, this assignment helped me understand how Python, SQL and pandas can work together in one project.



