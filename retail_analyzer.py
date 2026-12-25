import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class RetailAnalyzer:
    def __init__(self):
        self.data = None

    def load_data(self, file_path):
        if not file_path.endswith(".csv"):
            print("Invalid file format! Please enter a .csv file.")
            return False

        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")

            print("\nChecking missing values...")
            missing = False
            for col in self.data.columns:
                cnt = self.data[col].isnull().sum()
                if cnt > 0:
                    print(f"- {col} has {cnt} missing value(s)")
                    missing = True

            if not missing:
                print("No missing values found.")
            else:
                self.clean_data()

            return True
        except Exception as e:
            print("Error:", e)
            return False

    # Clean missing values and add Sales Percentage column
    def clean_data(self):
        if self.data["Quantity Sold"].isnull().sum() > 0:
            self.data["Quantity Sold"] = self.data["Quantity Sold"].fillna(
                self.data["Quantity Sold"].median()
            )

        if self.data["Price"].isnull().sum() > 0:
            self.data["Price"] = self.data["Price"].fillna(self.data["Price"].mean())

        self.data["Total Sales"] = self.data["Total Sales"].fillna(
            self.data["Price"] * self.data["Quantity Sold"]
        )

        self.data["Date"] = pd.to_datetime(self.data["Date"])

        sales_arr = np.array(self.data["Total Sales"])
        self.data["Sales Percentage"] = np.round((sales_arr / np.sum(sales_arr)) * 100, 2)

        print("Missing values fixed and Sales Percentage column added!")

    # Calculate key metrics using NumPy and Pandas
    def calculate_metrics(self):
        if self.data is None:
            print("\nLoad dataset first!")
            return

        sales_arr = np.array(self.data["Total Sales"])
        total_sales = np.sum(sales_arr)
        avg_sales = np.mean(sales_arr)

        if len(sales_arr) > 1 and sales_arr[0] != 0:
            growth = ((sales_arr[-1] - sales_arr[0]) / sales_arr[0]) * 100
        else:
            growth = 0

        top_prod = self.data.groupby("Product")["Quantity Sold"].sum().idxmax()
        top_qty = self.data.groupby("Product")["Quantity Sold"].sum().max()

        print("\n~ ~ ~ Key Sales Metrics ~ ~ ~")
        print(f"Total Sales: Rs. {total_sales:.2f}")
        print(f"Average Sales: Rs. {avg_sales:.2f}")
        print(f"Sales Growth Rate: {growth:.2f}%")
        print(f"Most Popular Product: {top_prod} ({int(top_qty)} units sold)")

    def filter_data(self, condition):
        if self.data is None:
            print("\nLoad dataset first!")
            return

        if condition == "category":
            cat = input("Enter Category (e.g., Electronics, Clothing, Footwear): ")
            res = self.data[self.data["Category"] == cat]
            if len(res) == 0:
                print("No data found for this category.")
            else:
                print("\nFiltered Data:")
                print(res)

        elif condition == "date":
            start = input("Enter Start Date (YYYY-MM-DD): ")
            end = input("Enter End Date (YYYY-MM-DD): ")
            res = self.data[(self.data["Date"] >= start) & (self.data["Date"] <= end)]
            if len(res) == 0:
                print("No data found in this date range.")
            else:
                print("\nFiltered Data:")
                print(res)
        else:
            print("Invalid condition.")

    def display_summary(self):
        if self.data is None:
            print("\nLoad dataset first!")
            return

        print("\n~ ~ ~ Retail Sales Summary Report ~ ~ ~")
        print("Total Records:", len(self.data))

        print("\nSales by Category:")
        print(self.data.groupby("Category")["Total Sales"].sum())

        print("\nSales by Product:")
        print(self.data.groupby("Product")["Total Sales"].sum())

        print("\nStatistical Summary:")
        print(self.data[["Price", "Quantity Sold", "Total Sales"]].describe())

    # Generate Matplotlib and Seaborn charts
    def visualize_data(self):
        if self.data is None:
            print("\nLoad dataset first!")
            return

        sns.set(style="darkgrid")

        print("\n~ ~ ~ Data Visualization ~ ~ ~")
        print("1. Bar Chart - Total Sales by Category")
        print("2. Line Graph - Sales Trend Over Time")
        print("3. Heatmap - Price vs Quantity Sold Correlation")
        ch = int(input("Enter your choice (1-3): "))

        plt.figure(figsize=(8, 5))

        if ch == 1:
            cat_sales = self.data.groupby("Category")["Total Sales"].sum()
            sns.barplot(x=cat_sales.index, y=cat_sales.values, color="skyblue")
            plt.title("Total Sales by Product Category")
            plt.xlabel("Category")
            plt.ylabel("Total Sales (Rs.)")

        elif ch == 2:
            date_sales = self.data.groupby("Date")["Total Sales"].sum()
            plt.plot(date_sales.index, date_sales.values, color="blue", marker="o", label="Total Sales")
            plt.title("Sales Trend Over Time")
            plt.xlabel("Date")
            plt.ylabel("Total Sales (Rs.)")
            plt.xticks(rotation=45)
            plt.legend()
            plt.grid(True)

        elif ch == 3:
            corr = self.data[["Price", "Quantity Sold", "Total Sales"]].corr()
            sns.heatmap(corr, annot=True, cmap="coolwarm")
            plt.title("Correlation Heatmap")

        else:
            print("Invalid choice.")
            return

        plt.tight_layout()
        plt.show()


# Main menu loop
obj = RetailAnalyzer()

print("\n+---------------------------------------+")
print("|      RETAIL SALES DATA ANALYZER       |")
print("+---------------------------------------+")

while True:
    path = input("\nEnter CSV file path (e.g., retail_sales.csv): ")
    if obj.load_data(path):
        break

while True:
    print("\n~ ~ ~ ~ ~ ~ ~ Main Menu ~ ~ ~ ~ ~ ~ ~")
    print("1. Calculate Key Metrics")
    print("2. Filter Data by Category")
    print("3. Filter Data by Date Range")
    print("4. Display Summary Report")
    print("5. Visualize Data")
    print("6. Exit")
    print("~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")

    choice = int(input("Enter your choice (1-6): "))

    if choice == 1:
        obj.calculate_metrics()
    elif choice == 2:
        obj.filter_data("category")
    elif choice == 3:
        obj.filter_data("date")
    elif choice == 4:
        obj.display_summary()
    elif choice == 5:
        obj.visualize_data()
    elif choice == 6:
        print("\n~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")
        print("Exiting Retail Sales Data Analyzer. Bye!")
        print("~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")
        break
    else:
        print("Invalid choice! Try again.")
        