
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


# Project folder location
BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "Data" / "house_prices.csv"
VISUAL_PATH = BASE_DIR / "Visualization"


def load_data():

    data = pd.read_csv(DATA_PATH)

    print("Dataset Loaded Successfully!")
    return data


def clean_data(data):

    # Fill missing numerical values
    for column in data.select_dtypes(include="number").columns:
        data[column] = data[column].fillna(data[column].median())

    # Fill missing text values
    for column in data.select_dtypes(include="object").columns:
        if data[column].isnull().any():
            data[column] = data[column].fillna(data[column].mode()[0])

    print("Data Cleaning Completed!")

    return data


def analyze_data(data):

    print("\nDATASET INFORMATION")
    print(data.info())

    print("\nSTATISTICAL SUMMARY")
    print(data.describe())

    print("\nCORRELATION")
    print(data.select_dtypes(include="number").corr())


def visualize_data(data):

    VISUAL_PATH.mkdir(exist_ok=True)

    # Correlation Heatmap
    correlation = data.select_dtypes(include="number").corr()

    plt.figure(figsize=(10, 6))
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("House Price Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(VISUAL_PATH / "correlation_heatmap.png")
    plt.close()

    # Area vs Price
    plt.figure(figsize=(10, 6))
    plt.scatter(data["area"], data["price"])
    plt.title("Area vs House Price")
    plt.xlabel("Area")
    plt.ylabel("Price")
    plt.tight_layout()
    plt.savefig(VISUAL_PATH / "area_vs_price.png")
    plt.close()

    # Price Distribution
    plt.figure(figsize=(10, 6))
    plt.hist(data["price"], bins=20)
    plt.title("House Price Distribution")
    plt.xlabel("Price")
    plt.ylabel("Number of Houses")
    plt.tight_layout()
    plt.savefig(VISUAL_PATH / "price_distribution.png")
    plt.close()

    # Bedroom vs Price
    for column, filename, title in [
        ("bedrooms", "bedroom_vs_price.png", "Average Price by Bedrooms"),
        ("bathrooms", "bathroom_vs_price.png", "Average Price by Bathrooms"),
        ("parking", "parking_vs_price.png", "Average Price by Parking")
    ]:

        if column in data.columns:
            values = data.groupby(column)["price"].mean()

            plt.figure(figsize=(8, 5))
            plt.bar(values.index.astype(str), values.values)
            plt.title(title)
            plt.xlabel(column.capitalize())
            plt.ylabel("Average House Price")
            plt.tight_layout()
            plt.savefig(VISUAL_PATH / filename)
            plt.close()

    print("\nAll Graphs Saved Successfully!")


def final_summary(data):

    print("\n========== FINAL PROJECT SUMMARY ==========")

    print("Total Houses:", len(data))
    print("Average Price:", data["price"].mean())
    print("Highest Price:", data["price"].max())
    print("Lowest Price:", data["price"].min())
    print("Average Area:", data["area"].mean())

    print("\n========== PROJECT COMPLETED ==========")
