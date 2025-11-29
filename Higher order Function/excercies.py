# 8)Check Palindromes in a List
# Task: Return True for words that are palindromes, otherwise False.
words = ["madam", "racecar", "python", "level"]
palindrome=list(map(lambda words:words==words[::-1], words))
print(palindrome)
# Output: [True, True, False, True]

#9)Add Two Lists Element-wise
#Task: Given two lists of the same length, return a list where each element 
# is the sum of elements from the same position.
a = [1, 2, 3]
b = [4, 5, 6]

# 10): Combine First and Last Names
# Task: Combine two lists of first and last names to full names
first_names = ["John", "Jane", "Alice"]
last_names = ["Doe", "Smith", "Wonderland"]
# Output: ['John Doe', 'Jane Smith', 'Alice Wonderland']