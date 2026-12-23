import pandas as pd
import matplotlib.pyplot as plt
import os

# Get CSV file path
filename = os.path.join(
    os.path.dirname(__file__),
    "covid_data.csv"
)

try:
    # Load COVID-19 dataset
    print("Loading COVID-19 Data...")

    df = pd.read_csv(filename)

    print("Dataset loaded successfully!")

    # Select required columns
    df = df[["country", "date", "total_cases"]]

    # Convert total cases into numeric values
    df["total_cases"] = pd.to_numeric(
        df["total_cases"],
        errors="coerce"
    )

    # Remove missing values
    df = df.dropna(subset=["total_cases"])

    # Remove aggregate records
    excluded = [
        "World",
        "Asia",
        "Europe",
        "Africa",
        "North America",
        "South America",
        "Oceania",
        "European Union"
    ]

    df = df[~df["country"].isin(excluded)]

    # Sort data by date
    df = df.sort_values("date")

    # Get latest data for each country
    latest_data = df.groupby("country").tail(1)

    # Find top 5 countries
    top_countries = latest_data.sort_values(
        by="total_cases",
        ascending=False
    ).head(5)

    # Display top 5 countries
    print("\nTOP 5 COUNTRIES BY TOTAL COVID-19 CASES")
    print("----------------------------------------")

    print(
        top_countries[
            ["country", "total_cases"]
        ].to_string(index=False)
    )

    # Create bar chart
    plt.figure(figsize=(10, 6))

    plt.bar(
        top_countries["country"],
        top_countries["total_cases"]
    )

    # Add chart title and labels
    plt.title("Top 5 Countries by Total COVID-19 Cases")
    plt.xlabel("Countries")
    plt.ylabel("Total COVID-19 Cases")

    plt.xticks(rotation=30)

    plt.tight_layout()

    # Display chart
    plt.show()

except FileNotFoundError:
    print("Error: covid_data.csv file not found!")

except KeyError as e:
    print("Required column missing:", e)

except Exception as e:
    print("Something went wrong:", e)