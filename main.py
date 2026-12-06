choice = input("""
SMART ELECTRICITY CONSUMPTION
PREDICTION AND ANALYSIS SYSTEM

1. Electricity Analysis
2. Electricity Consumption Prediction

Enter your choice (1 or 2): """)

if choice == "1":
    import analysis

elif choice == "2":
    import prediction

else:
    print("Invalid choice!")