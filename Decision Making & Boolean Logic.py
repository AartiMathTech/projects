"""1. Boolean Basics

Write a program that:

takes an integer as input

prints True if the number is even

prints False otherwise

Use comparison and boolean expression, not if-else."""
a=int(input("Enter a number: "))
result= (a%2==0)
print(f" Given number is even: {result}")

"""2. Comparison Operators

Ask the user for their age.
Print:

"Teenager" if the age is between 13 and 19 (inclusive)

"Not a Teenager" otherwise

Use chained comparison."""

age=int(input("Enter your age: "))
if 13<= age <= 19:
    result="Teenager"
else:
    result=" Not a Teenager"
print(result)

""" 3. Logical Operators

Ask the user for two numbers.
Print:

"Both positive" if both numbers are greater than zero

"   Aleast one negative" otherwise

Use and and or, no if nesting here."""
a= float(input())
b= float(input())
if (a>0 and b>0):
    Result="Positive"
else:
    Result=" Aleast one negative"
print(Result)

"""4.Simple If-Else

Input marks (0–100).

If marks ≥ 35: print "Pass"

Else: print "Fail"

Basic warm-up."""
Marks=int(input("Enter a marks between 0 to 100: "))
Result="Pass" if Marks >= 35 else "Fail"
print(Result)

"""5. Nested Decision

Take an integer input.

If it's positive

check if it's also even → print "Positive Even"

else → print "Positive Odd"

If it's negative → print "Negative"

Else → print "Zero"

This tests nested ifs."""

a=int(input(" Enter a number: "))
if a>0:
    if a%2==0:
        result="Positive Even"
    else:
        result="Positive Odd"
elif a<0:
    result="Negative"
else:
    result="Zero"
print(result)

"""6.Conditional Expression (Ternary)

Rewrite this using one single line:"""

num = int(input())
result="Big" if num >100 else "Small"
print(result)

"""7. Multiple Conditions

A user enters a temperature.
Print:

"Hot" if temp > 30

"Warm" if 20 < temp ≤ 30

"Cold" otherwise

Use if / elif / else — not nested."""
T=float(input("Enter a temperature: "))
if T > 30:
    temp="Hot"
elif 20 < T <= 30:
    temp="Warm"
else:
    temp="Cold"
print("Today's temperature is ",temp)

"""8. Boolean as Result

Take two integers.
Without using if-else, print whether the first number is a multiple of the second.

Expected output: True or False."""
a=int(input(" Enter your first no.: "))
b=int(input(" Enter your second no.: "))
M=(a%b==0)
print(M)

"""9. Complex Condition

Input three numbers: a, b, c.
Print "Valid Triangle" if all sides are positive and satisfy the triangle inequality.
Otherwise, print "Invalid".

This tests combined logical and comparison operators."""
a=float(input("a: "))
b=float(input("b: "))
c=float(input("c: "))

if (a>0 and b>0 and c>0) and (a<b+c and b<a+c and c<a+b) :
    result="Valid Triangle"
else:
    result="Invalid"
print(result)