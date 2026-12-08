# Q3: Main program:
# Import the mymath module and call its functions based on the user's choice.

import mymath


def main():
    while True:
        print("\n----- MYMATH MODULE -----")
        print("1. Find factorial")
        print("2. Check prime number")
        print("3. Reverse a number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Thank you!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select 1 to 4.")
            continue

        try:
            number = int(input("Enter an integer: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if choice == "1":
            try:
                print("Factorial:", mymath.factorial(number))
            except ValueError as error:
                print(error)
        elif choice == "2":
            if mymath.is_prime(number):
                print(number, "is a prime number.")
            else:
                print(number, "is not a prime number.")
        elif choice == "3":
            print("Reversed number:", mymath.reverse_number(number))


if __name__ == "__main__":
    main()
