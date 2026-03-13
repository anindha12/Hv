Input = tuple(float(x) for x in input("Enter numbers (comma-separated): ").split(','))
if all(x % 2 == 0 for x in Input):
    print("The numbers", Input, "are even.")
else:
    print("The numbers", Input, "are odd.")   

Input1 = input("Enter a fruit name: ")
capitalized_word = Input1.capitalize()
word_list = [capitalized_word]
print(word_list)
