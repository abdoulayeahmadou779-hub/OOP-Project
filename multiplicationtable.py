def print_multiplication_table(number, limit):
    print(f"Multiplication Table for {number}:")
    for i in range(1, limit + 1):
        result = number * i
        print(f"{number} x {i} = {result}")

# Main function to take user input
def main():
    number = int(input("Enter the number for which you want the multiplication table: "))
    limit = int(input("Enter the limit for the multiplication table: "))

    print_multiplication_table(number, limit)

# Run the program
if __name__ == "__main__":
    main()
