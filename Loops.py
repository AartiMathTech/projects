""" calculate the sum of odd numbers between n1 and n2
Write a program that reads two integer values, n1 and n2.
Use a while loop to calculate the sum of odd numbers between n1 and n2 (inclusive of n1 and n2).
Remember, a number is odd if number % 2 != 0.
n1=int(input("n1 = "))
n2=int(input("n2 = "))
start=min(n1,n2)
end=max(n1,n2)

total=0
index=start
while index<=end:
    if index%2!=0:
        total=total+index

    index=index+1
print(total)"""
"""1. Count the number of vowels in a string

Task:
Take a string as input.
Use a while loop to count how many vowels (a, e, i, o, u) are inside it.

Hint:
Loop through the string using an index."""
str=input(" Enter a word: ")
index=0
x=("a","e","i","o","u","A","E","O","I","U")
count=0
while index<len(str):
    if str[index] in x:
        count+=1
    index+=1
print(count)

"""Reverse a number using while

Task:
Input: 1234
Output: 4321

Hint:
Take last digit using % 10
Build reversed number using:
rev = rev * 10 + last_digit"""
N=int(input("n= "))
rev=0
while N>0:
    last_digit = N % 10
    rev=rev*10+last_digit
    N=N//10
print(rev)

#Reverse a string
s=input("s: ")
rev=" "
i=len(s)-1
while i>=0:
    rev=rev+s[i]
    i-=1
print(rev)

"""Print all multiples of 5 between two numbers

Example:
Input: 3 and 28
Output: 5, 10, 15, 20, 25

Hint:
Start from the minimum of n1 and n2."""
n1=int(input())
n2=int(input())
str=min(n1,n2)
end=max(n1,n2)
i=str
while i<=end:
    if i%5==0:
      print(i)
    i=i+1

"""Find sum of digits of a number

Input: 567
Output: 5 + 6 + 7 = 18

Hint:
Keep extracting digits using % 10."""
n=int(input())
sum=0
s=""
while n>0:
    last_digit=n%10
    n=n//10
    sum=last_digit+sum
    s=str(last_digit)+"+" + s
s=s[:-1]
print(s," = ",sum)

str_var = "A string"

count = 0
for c in str_var:
    count += 1

print(count)

#Print Multiples of 3 and 5
n1=int(input("n1="))
n2=int(input("n2="))
strt=min(n1,n2)
end=max(n1,n2)
#TODO: multiple of 3 and 5 between n1 and n2
for i in range(strt,end+1):
    if i%3==0 and i%5==0:
        print(i)
#Count Even Numbers
count=0
for i in range(strt,end+1):
  if i % 2 == 0:
      count+=1
print(count)

#TODO: Print all numbers between them in reverse order, skipping multiples of 4.
for n in range(end,strt-1,-1):
    if n%4!=0:
     print(n)
#TODO: Find the sum of all odd numbers between them (inclusive).
total=0
for i in range(strt,end +1):
    if i%2!=0:
        total+=i
print(total)

