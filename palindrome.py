str1 = 'a,b,c,d,c,b,a'

# Remove commas to get the raw sequence
str2 = str1.replace(',', '')

# Reverse the sequence
reverse_value = str2[::-1]

print(f"Original (processed): {str2}")
print(f"Reversed: {reverse_value}")

# Check if equal
is_palindrome = (reverse_value == str2)
print(f"Is Palindrome: {is_palindrome}")
