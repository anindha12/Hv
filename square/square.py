var1 = tuple(float(x) for x in input("Enter numbers for square (comma-separated): ").split(','))
squares = [x ** 2 for x in var1]

even_squares = [sq for sq in squares if sq % 2 == 0]
odd_squares = [sq for sq in squares if sq % 2 != 0]

print("The squares of", var1, "are", squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)   