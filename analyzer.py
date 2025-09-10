import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

def main():
    print("Analyzing Data with Pandas and Visualizing Results with Matplotlib\n")

    try:
        # -----------------------------
        # Task 1: Load and Explore the Dataset
        # -----------------------------
        iris = load_iris(as_frame=True)
        df = iris.frame  # Load as pandas DataFrame
        df["species"] = iris.target_names[iris.target]  # Add categorical labels

        print("First 5 rows of dataset:")
        print(df.head(), "\n")

        print("Dataset info:")
        print(df.info(), "\n")

        # Check missing values
        print("Missing values per column:")
        print(df.isnull().sum(), "\n")

        # No missing values in Iris, but let's demonstrate cleaning
        df = df.dropna()

        # -----------------------------
        # Task 2: Basic Data Analysis
        # -----------------------------
        print("Basic statistics of numerical columns:")
        print(df.describe(), "\n")

        print("Mean measurements grouped by species:")
        grouped_means = df.groupby("species").mean()
        print(grouped_means, "\n")

        # -----------------------------
        # Task 3: Data Visualization
        # -----------------------------
        plt.style.use("seaborn-v0_8")

        # 1. Line chart (simulate time-series trend using index vs sepal length)
        plt.figure(figsize=(8,5))
        plt.plot(df.index, df["sepal length (cm)"], label="Sepal Length")
        plt.title("Line Chart: Sepal Length over Samples")
        plt.xlabel("Sample Index")
        plt.ylabel("Sepal Length (cm)")
        plt.legend()
        plt.show()

        # 2. Bar chart (average petal length per species)
        plt.figure(figsize=(8,5))
        grouped_means["petal length (cm)"].plot(kind="bar", color=["skyblue","lightgreen","salmon"])
        plt.title("Average Petal Length by Species")
        plt.xlabel("Species")
        plt.ylabel("Petal Length (cm)")
        plt.show()

        # 3. Histogram (distribution of sepal width)
        plt.figure(figsize=(8,5))
        plt.hist(df["sepal width (cm)"], bins=15, color="purple", edgecolor="black", alpha=0.7)
        plt.title("Histogram: Sepal Width Distribution")
        plt.xlabel("Sepal Width (cm)")
        plt.ylabel("Frequency")
        plt.show()

        # 4. Scatter plot (sepal length vs petal length)
        plt.figure(figsize=(8,5))
        sns.scatterplot(data=df, x="sepal length (cm)", y="petal length (cm)", hue="species", style="species")
        plt.title("Scatter Plot: Sepal Length vs Petal Length")
        plt.xlabel("Sepal Length (cm)")
        plt.ylabel("Petal Length (cm)")
        plt.legend(title="Species")
        plt.show()

    except FileNotFoundError:
        print("✗ Error: Dataset file not found.")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
