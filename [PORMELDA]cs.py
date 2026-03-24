def sum_of_numbers_to_age():
    """
    This program asks the user for their age and calculates the sum of all numbers from 1 to that age.
    """
    try:
        age = int(input("Hi there! Please enter your age: "))
        if age <= 0:
            print("Please enter a valid age greater than 0.")
            return

        total_sum = 0
        for number in range(1, age + 1):
            total_sum += number

        print("The sum of all numbers from 1 to", age, "is:", total_sum)

    except ValueError:
        print("Invalid input. Please enter a number.")

sum_of_numbers_to_age()
