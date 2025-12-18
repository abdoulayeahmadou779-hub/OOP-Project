import cmath  # To handle complex square roots if necessary

def find_roots(a, b, c):
    # Calculate the discriminant
    discriminant = (b**2) - (4 * a * c)
    # This will return an imaginary number if b^2 < 4ac

    # Calculate two roots using the quadratic formula
    root1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
    root2 = (-b - cmath.sqrt(discriminant)) / (2 * a)

    return root1, root2

# Main function to take user input
def main():
    print("Quadratic equation: ax^2 + bx + c = 0")
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))

    if a == 0:
        print("Coefficient 'a' cannot be zero for a quadratic equation.")
        return

    roots = find_roots(a, b, c)
    print(f"The roots of the equation are: {roots[0]} and {roots[1]}")

# Run the program
if __name__ == "__main__":
    main()
