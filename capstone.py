# Electricity Use Summary Dashboard
# Name: tammna
# Date: 02/dec/2025
# Project: Electricity Use Summary

import csv
import matplotlib.pyplot as plt

data = []   


# Load CSV Files
def load_data():
    global data
    data = []  
    n = int(input("How many CSV files do you want to load? (1-3): "))

    for i in range(n):
        filename = input(f"Enter CSV file {i+1} name:jan.csv ")
        try:
            with open(filename, "r") as f:
                reader = csv.reader(f)
                next(reader)   
                for row in reader:
                    date = row[0]
                    units = float(row[1])
                    data.append([date, units])
            print(f"{filename} loaded successfully.\n")
        except:
            print("Error loading file.\n")


# Usage Analysis

def show_analysis():
    if not data:
        print("No data loaded.\n")
        return

    total = sum(x[1] for x in data)
    avg = total / len(data)
    max_day = max(data, key=lambda x: x[1])
    min_day = min(data, key=lambda x: x[1])

    print("\n--- Electricity Usage Summary ---")
    print(f"Total Units Used: {total}")
    print(f"Average Daily Usage: {avg:.2f}")
    print(f"Maximum Usage: {max_day[1]} on {max_day[0]}")
    print(f"Minimum Usage: {min_day[1]} on {min_day[0]}")
    print("-\n")


# Plot Usage

def plot_usage():
    if not data:
        print("No data to plot.\n")
        return

    dates = [x[0] for x in data]
    units = [x[1] for x in data]

    plt.figure(figsize=(8,4))
    plt.plot(dates, units, marker='o')
    plt.xticks(rotation=45)
    plt.title("Electricity Usage Trend")
    plt.xlabel("Date")
    plt.ylabel("Units")
    plt.tight_layout()
    plt.savefig("usage_plot.png")
    plt.show()
    print("Plot saved as usage_plot.png\n")

# Export Summary to CSV

def export_results():
    if not data:
        print("No data to export.\n")
        return

    with open("electricity_summary_output.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Units"])
        writer.writerows(data)

    print("Data exported as electricity_summary_output.csv\n")


# Menu

def menu():
    while True:
        print("----- Electricity Use Dashboard -----")
        print("1. Load data from CSV files")
        print("2. View usage analysis")
        print("3. Plot usage trend")
        print("4. Export results")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            load_data()
        elif choice == "2":
            show_analysis()
        elif choice == "3":
            plot_usage()
        elif choice == "4":
            export_results()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")

# Run program
menu()
