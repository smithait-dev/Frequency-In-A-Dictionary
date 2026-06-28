test_dict = eval(input("Enter a dictionary: "))
val = input("Enter the value to check frequency: ")
frequency = list(test_dict.values()).count(eval(val))

print(f"The frequency of value {val} is: {frequency}")
