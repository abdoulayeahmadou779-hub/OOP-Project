def determine_nature_of_roots(a, b, c):
    # Calculate the discriminant
    discriminant = b**2 - 4 * a * c

    # Determine the nature of the roots based on the discriminant
    if discriminant > 0:
        return "Two distinct real roots"
    elif discriminant == 0:
        return "One real root (repeated)"
    else:
        return "Two complex roots"

# Main function to take user input
def main():
    print("Quadratic equation: ax^2 + bx + c = 0")
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))

    if a == 0:
        print("Coefficient 'a' cannot be zero for a quadratic equation.")
        return

    nature_of_roots = determine_nature_of_roots(a, b, c)
    print(f"The nature of the roots is: {nature_of_roots}")

# Run the program
if __name__ == "__main__":
    main()
