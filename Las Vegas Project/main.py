def show_program_info():
    print("\n--- Program Information ---")
    print("This program analyzes TripAdvisor hotel reviews from Las Vegas.")
    print("It provides hotel performance insights, visual analysis,")
    print("relationship exploration, and a basic prediction model.")
    print("The analysis is based on the LasVegasTripAdvisorReviews dataset.")


def show_analytics_info():
    print("\n--- Analytics Overview ---")
    print("Hotel Performance Insights:")
    print("- Top-rated hotels")
    print("- Hotel rankings by region and amenities")
    print("\nVisual Data Storytelling:")
    print("- Score distributions and boxplots")
    print("\nRelationship Exploration:")
    print("- Member experience vs helpful votes")
    print("- Amenities and review score relationships")
    print("\nFor detailed results, please refer to the notebooks and plots folder.")


def show_prediction_info():
    print("\n--- Hotel Score Prediction ---")
    print("A linear regression model was used to predict hotel review scores.")
    print("Model performance was evaluated using R-squared and MSE.")
    print("Key influencing factors were identified using model coefficients.")
    print("See Part3_Forecasting.ipynb for full details.")


def show_help():
    print("\n--- Help ---")
    print("Choose a number between 1 and 5 to navigate the program.")
    print("Each section provides information about a part of the project.")
    print("Plots generated during the analysis are saved in the 'plots' folder.")
    print("Enter 5 to exit the program.")


def main_menu():
    while True:
        print("\n===== Hotel Analytics Menu =====")
        print("1. Program Info")
        print("2. Analytics Overview")
        print("3. Hotel Score Prediction")
        print("4. Help")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "":
            continue

        try:
            choice = int(choice)
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue

        match choice:
            case 1:
                show_program_info()
            case 2:
                show_analytics_info()
            case 3:
                show_prediction_info()
            case 4:
                show_help()
            case 5:
                print("Exiting program. Goodbye!")
                break
            case _:
                print("Invalid number. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main_menu()
