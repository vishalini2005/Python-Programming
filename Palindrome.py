str = input('Enter a string:')
rev = str[::-1]
if str == rev:
    print('Given string is palindrome')
else:
    print('Given string is not a palindrome')