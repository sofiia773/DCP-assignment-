
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("drinks.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check date format
df["date"] = pd.to_datetime(
    df["date"], format="%d-%m-%Y", errors="coerce"
)

print("\nInvalid dates:")
print(df[df["date"].isnull()])

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check energy ratings
print("\nInvalid energy ratings:")
print(df[~df["energy"].between(1, 5)])

# Check taste ratings
print("\nInvalid taste ratings:")
print(df[~df["taste_rating"].between(1, 5)])

# Stop if data contains errors
if (df.isnull().any().any()
    or not df["energy"].between(1, 5).all()
    or not df["taste_rating"].between(1, 5).all()):
    print("Data validation failed!")
    exit()

print("\nData validation passed!")

# Connect to SQLite database
conn = sqlite3.connect("drinks.db")

# Save CSV data to SQLite
df.to_sql("drinks", conn, if_exists="replace", index=False)

print("\nData saved successfully!")

# Load data from SQLite into pandas
db_df = pd.read_sql("SELECT * FROM drinks", conn)

# Change date format for display
db_df["date"] = pd.to_datetime(db_df["date"]).dt.strftime("%d-%m-%Y")


# Interactive Menu
while True:

    print("\n===== DAILY DRINK TRACKER =====")
    print("1. Show all drinks")
    print("2. Number of drinks by type")
    print("3. Average taste rating")
    print("4. Most popular drink by location")
    print("5. Average energy by drink type")
    print("6. Show charts")
    print("0. Exit")

    # Ask user to choose an option
    choice = input("\nEnter your choice: ")

    if choice == "0":
        print("Goodbye!")
        break

    elif choice == "1":

        # Show all drinks
        print("\nAll drinks:\n")
        print(db_df)

    elif choice == "2":

        # Count drinks by type using SQL
        query = """
        SELECT drink_type, COUNT(*) AS total
        FROM drinks
        GROUP BY drink_type
        ORDER BY total DESC
        """

        result = pd.read_sql_query(query, conn)

        print("\nNumber of drinks by type:\n")
        print(result)

    elif choice == "3":

        # Calculate average taste rating using SQL
        query = """
        SELECT drink_type, AVG(taste_rating) AS average_taste
        FROM drinks
        GROUP BY drink_type
        ORDER BY average_taste DESC
        """

        result = pd.read_sql_query(query, conn).round(2)

        print("\nAverage taste rating by drink type:\n")
        print(result)

    elif choice == "4":

        # Count drinks by location and drink type
        query = """
        SELECT location, drink_type, COUNT(*) AS total
        FROM drinks
        GROUP BY location, drink_type
        ORDER BY location, total DESC
        """

        result = pd.read_sql_query(query, conn)

        # Keep one most popular drink for each location
        popular_drinks = result.drop_duplicates(subset="location")

        print("\nMost popular drink by location:\n")
        print(popular_drinks.to_string(index=False))

    elif choice == "5":

        # Calculate average energy using pandas
        average_energy = db_df.groupby("drink_type")["energy"].mean().round(2)

        print("\nAverage energy level by drink type:\n")
        print(average_energy)

    elif choice == "6":

        # Bar chart, number of drinks by type
        drink_counts = db_df["drink_type"].value_counts()

        plt.figure()
        plt.bar(drink_counts.index, drink_counts.values)

        plt.title("Number of Drinks by Type")
        plt.xlabel("Drink Type")
        plt.ylabel("Number of Drinks")

        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig("drinks_chart.png")
        plt.show()

        # Bar chart, average energy by drink type
        average_energy = db_df.groupby("drink_type")["energy"].mean().round(2)

        plt.figure()
        plt.bar(average_energy.index, average_energy.values)

        plt.title("Average Energy Level by Drink Type")
        plt.xlabel("Drink Type")
        plt.ylabel("Average Energy Level")

        plt.ylim(0, 5)
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig("energy_chart.png")
        plt.show()

        # Line chart, average energy by date
        dates = pd.to_datetime(db_df["date"], format="%d-%m-%Y")

        # Calculate average energy for each day
        daily_energy = db_df.groupby(dates)["energy"].mean().round(2)

        plt.figure()
        plt.plot(daily_energy.index, daily_energy.values, marker="o")

        plt.title("Average Energy Level by Date")
        plt.xlabel("Date")
        plt.ylabel("Average Energy Level")

        plt.ylim(0, 5)
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig("daily_energy_chart.png")
        plt.show()

    else:
        # If user enters a wrong option
        print("\nInvalid choice. Please try again.")

# Close database connection
conn.close()
