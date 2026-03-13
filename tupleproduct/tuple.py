tuple1 = tuple(float(x) for x in input("Enter numbers for first tuple (comma-separated): ").split(','))
tuple2 = tuple(float(x) for x in input("Enter numbers for second tuple (comma-separated): ").split(','))
 

Function1 = (input("Do you want to add , subtract, multiply or divide the two tuples? (Choose one): "))
if Function1.lower() == "add":
    result = tuple1 + tuple2
    print("The result of adding the two tuples is:", result)
elif Function1.lower() == "subtract":
    result = tuple1 - tuple2
    print("The result of subtracting the two tuples is:", result)
elif Function1.lower() == "multiply":
    result = tuple1 * tuple2
    print("The result of multiplying the two tuples is:", result)
elif Function1.lower() == "divide":
    if tuple2 != 0:
        result = tuple1 / tuple2
        print("The result of dividing the two tuples is:", result)
    else:
        print("Error: Cannot divide by zero.")