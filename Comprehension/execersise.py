# Exercise 1 - rewrite the above example code using list comprehension syntax.
 # a variable named uppercased_fruits to hold the output of the list comprehension.
 #Output should be ['MANGO', 'KIWI', etc...]
list=['Mango','Kiwi','Banana','Orange']
upper=[i.upper() for i in list]
print(upper)

# Exercise 2 - create a variable named capitalized_fruits and use list comprehension syntax to produce output like ['Mango', 'Kiwi', 'Strawberry', etc...]
list=['MANGO', 'KIWI', 'BANANA', 'ORANGE']
capitalized_fruits=[i.capitalize() for i in list]
print(capitalized_fruits)
# Exercise 3 - Use a list comprehension to make a variable named fruits_with_more_than_two_vowels. Hint: You'll need a way to check if something is a vowel.
list=['Mango','Kiwi','Banana','Orange']
fruits_with_more_than_two_vowels=[i for i in list if len([c for c in i if c in 'aeiou'])>2]
print(fruits_with_more_than_two_vowels)

# Exercise 4 - make a variable named fruits_with_only_two_vowels. The result should be ['mango', 'kiwi', 'strawberry']
list=['Mango','Kiwi','Banana','Orange']
fruits_with_only_two_vowels=[i for i in list if len([c for c in i if c.lower() in 'aeiou'])==2]
print(fruits_with_only_two_vowels)
# Exercise 5 - make a list that contains each fruit with more than 5 characters
list=['Mango','Kiwi','Banana','Orange']
g5=[l for l in list if len(l)>5]
print(g5)

# Exercise 6 - make a list that contains each fruit with exactly 5 characters
list=['Mango','Kiwi','Banana','Orange','Apple']
e5=[l for l in list if len(l)==5]
print(e5)

# Exercise 7 - Make a list that contains fruits that have less than 5 characters
list=['Mango','Kiwi','Banana','Orange','Apple']
l5=[l for l in list if len(l)<5]
print(l5)

# Exercise 8 - Make a list containing the number of characters in each fruit. Output would be [5, 4, 10, etc... ]
list=['Mango','Kiwi','Banana','Orange','Apple']
charac=[len(f) for f in list]
print(charac)
# Exercise 9 - Make a variable named fruits_with_letter_a that contains a list of only the fruits that contain the letter "a"
list=['Mango','Kiwi','Banana','Orange','Apple']
fruits_with_letter_a=[f for f in list if "a" in f.lower()]
print(fruits_with_letter_a)
# Exercise 10 - Make a variable named even_numbers that holds only the even numbers 
num=[1,2,3,4,5,6,7,8]
even_numbers=[n for n in num if n%2==0]
print(even_numbers)
# Exercise 11 - Make a variable named odd_numbers that holds only the odd numbers
num=[1,2,3,4,5,6,7,8]
odd_numbers=[n for n in num if n%2!=0]
print(odd_numbers)
# Exercise 12 - Make a variable named positive_numbers that holds only the positive numbers
num=[-1,1,-2,2,-3,3,-4,4]
positive_numbers=[n for n in num if n>0]
print(positive_numbers)
# Exercise 13 - Make a variable named negative_numbers that holds only the negative numbers
num=[-1,1,-2,2,-3,3,-4,4]
negative_numbers=[n for n in num if n<0]
print(negative_numbers)
# Exercise 14 - use a list comprehension w/ a conditional in order to produce a list of numbers with 2 or more numerals
product=['Iphone15','Samsung2334','iphone10','oppo234']
pdt=[p for p in product if len([d for d in p if d.isdigit()])>2]
print(pdt)
# Exercise 15 - Make a variable named numbers_squared that contains the numbers list with each element squared. Output is [4, 9, 16, etc...]
num=[1,2,3,4,5]
numbers_squared=[n**2 for n in num]
print(numbers_squared)
# Exercise 16 - Make a variable named odd_negative_numbers that contains only the numbers that are both odd and negative.
num=[-1,1,-2,2,-3,3,-4,4]
odd_negative_numbers=[n for n in num if n%2!=0 and n<0]
print(odd_negative_numbers)
# Exercise 17 - Make a variable named numbers_plus_5. In it, return a list containing each number plus five.
num=[2,3,76,34,23]
numbers_plus_5=[n+5 for n in num]
print(numbers_plus_5)
