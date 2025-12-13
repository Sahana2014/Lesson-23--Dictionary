# Here's a test dictionary - {'Codingal' : 3, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}
#Print this test dictionary and ask the user to enter the value they want to check the frequency (number of occurrences) in the test dictionary. Then print the frequency of that value.

test_dict = {'Codingal' : 3, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}
print("The test dictionary is : ")
print(test_dict)
value = input("Enter the value to check its frequency: ")
print("The frequency of the value", value, "is : ")
print(test_dict.get(value, 'Not Found'))
