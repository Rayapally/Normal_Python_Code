def calculate_bmi():
    # Get user input for weight in kilograms and height in meters
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

    # Calculate BMI using the formula: weight / (height^2)
    bmi = weight / (height ** 2)

    # Display the calculated BMI rounded to 2 decimal places
    print(f"\nYour BMI is: {bmi:.2f}")

    # Determine the BMI category
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"Category: {category}")

# Run the function
if __name__ == "__main__":
    calculate_bmi()
if __name__ == "__main__":
    calculate_Aami()
