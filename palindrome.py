value = input("Enter a word or number: ")

if value == value[::-1]:
    print("It is a Palindrome!")
else:
    print("It is not a Palindrome.")
