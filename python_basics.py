"""Beginner examples for variables, math, input, lists, and control flow."""

import random


def percentage_change(start_price, end_price):
    """Return the percentage change from start_price to end_price."""
    return (end_price - start_price) / start_price * 100


def stock_purchase_total(price, number_of_shares):
    """Return the total cost of buying shares at the given price."""
    return price * number_of_shares


def number_sign(number):
    """Describe whether a number is positive, negative, or zero."""
    if number < 0:
        return "negative"
    if number > 0:
        return "positive"
    return "zero"


def addition(first_number, second_number, third_number):
    """Add three numbers and return the total."""
    return first_number + second_number + third_number


def play_guessing_game():
    """Keep asking until the user guesses a random number from 1 to 100."""
    secret_number = random.randint(1, 100)

    while True:
        try:
            guess = int(input("Enter your guess between 1 and 100: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Your guess must be between 1 and 100.")
        elif guess == secret_number:
            print("You are right, great job!")
            break
        elif guess < secret_number:
            print("Your guess is low, try again!")
        else:
            print("Your guess is high, try again!")


def main():
    # Variables and assignment: each assignment replaces the previous value.
    x = 250
    y = 500.5
    y = 300.5
    print("x:", x, "| type:", type(x).__name__)
    print("y:", y, "| type:", type(y).__name__)

    z = 1000
    z = 2000
    z = 5000
    z = 6000
    print("The last value assigned to z is:", z)

    # Basic math and percentage change.
    value = 20
    value = value + 4
    inventory = 50 * 3
    shares = 550 / 128
    apple_return = percentage_change(135, 150)
    print("20 increased by 4:", value)
    print("Grocery inventory value:", inventory)
    print("Shares purchasable with $550 at $128 each:", shares)
    print("AAPL percentage change:", apple_return)

    # Strings and input.
    name = input("Welcome to the store. Please enter your name: ")
    country = input("Enter your country: ")
    email = input("Enter your email: ")
    print("Welcome, {} from {}. Your email is {}.".format(name, country, email))

    stock_price = float(input("Enter the price of the stock you want to buy: "))
    number_of_shares = int(input("Enter the number of stocks you want to buy: "))
    stock_name = input("Enter the name of the stock you want to buy: ")
    total = stock_purchase_total(stock_price, number_of_shares)
    print(
        "The total funds required to buy {} shares of {} at {} is: {:g}".format(
            number_of_shares, stock_name, stock_price, total
        )
    )

    # Lists, indexing, and comparisons.
    grocery_list = ["milk", "rice", "eggs", "bread", "oranges", "water"]
    print("First item:", grocery_list[0])
    print("Second item:", grocery_list[1])
    print("Last item:", grocery_list[-1])

    if name == "Ryan":
        print("Access granted")
    else:
        print("Access denied")

    number = int(input("Enter an integer to check whether it is even or odd: "))
    if number % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")
    print("That number is", number_sign(number))

    # Functions and loops.
    print("5 multiplied by 6:", 5 * 6)
    first = int(input("Enter the first number to add: "))
    second = int(input("Enter the second number to add: "))
    third = int(input("Enter the third number to add: "))
    print("The sum is:", addition(first, second, third))

    print("Counting from 1 to 10 with a for loop:")
    for count in range(1, 11):
        print(count)

    print("Counting from 1 to 10 with a while loop:")
    count = 1
    while count <= 10:
        print(count)
        count += 1

    play_guessing_game()


if __name__ == "__main__":
    main()
