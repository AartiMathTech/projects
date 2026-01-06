"""Assignment: Objects (Strings, Lists, Tuples, Variables)
1. String Slicing & Indexing

Take a string input from the user.

Print:

The first character

The last character

Characters from index 2 to 6

The entire string reversed"""
word=input("Enter a word: ")
print(f" first character: {word[0]}, last character: {word[-1]}, {word[2:6]}")
print(f" reversed: {word[::-1]}")


#String Methods

sentance=input("Enter a sentance")
#sentence in uppercase
print(f" Uppercase: {sentance.upper()}")

#sentence in lowercase
print(f" Lowercase: {sentance.lower()}")


#sentence with all spaces removed
print(f" all spaces removed: {sentance.replace(" ","")} ")

#length of the sentence
print(len(sentance))
"""3. Formatted Strings

Ask the user for:

Their name

Their favourite food

Their city

Print the sentence using f-string:"""
name=input(" jerk enter your name: ")
favourite_food=input(" i dont f care but enter your favourite food: ")
city=input("I want to know which city produce such a jerk: ")

print(f" Respected {name} is from {city} city and sir\'s favourite food is {favourite_food}")

#Variables Revisited

#Create variables:

a = 10
b = 25
c = "Python"


"""Now:

Print the sum of a and b

Print a and b swapped using:
a, b = b, a

Concatenate c with your name

Print the type of all three variable"""
a=10
b=25
c="Python"
print(f" sum of a and b: {a+b}")
a,b=b,a
print(a,b)

name="Nisha"
result=name+c
print(result)

"""List Basics — Modifying

Start with:

fruits = ["apple", "banana", "cherry"]


Do the following:

Add "mango"

Insert "orange" at index 1

Remove "banana"

Replace the last element with "kiwi"

Print the final list"""
fruits = ["apple", "banana", "cherry"]

# Add mango
fruits.append("mango")

print(fruits)
#Insert "orange" at index 1
fruits.insert(1,"orange")
print(fruits)

#Replace the last element with "kiwi"
fruits[-1]="kiwi"
print(fruits)

#Remove "banana"
fruits.remove("banana")
print(fruits)

#List Basics — Slicing

nums = [10, 20, 30, 40, 50, 60]


"""Print:

First two elements

Last three elements

Middle slice (index 2 to 4)

Reversed list"""
nums = [10, 20, 30, 40, 50, 60]
print(nums[:2])
print(nums[-3:])
print(nums[2:5])
print(nums[::-1])

#7. Tuple Basics

#Create a tuple:

colors = ("red", "green", "blue")


"""Do these:

Print the first color

Print the last color

Try to change "green" to "yellow" and note what happens

Convert the tuple to a list

Add "yellow" to the list version"""

colors = ("red", "green", "blue")
print(colors[0])
print(colors[-1])

list=list(colors)
colors[1]


list.append("yellow")
print(list)