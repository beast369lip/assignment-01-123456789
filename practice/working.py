# age = 17
# message = "Eligible" if age >= 18 else "Not eligible"
# print(message)

user_string = input("enter your string:")
if user_string == "":
    print("no string entered by the user, please try again:")
else:
    reversed_string = user_string[::-1]
    print("reversed string is:", reversed_string)
