#LEVEL 1
# #Print numbers from 1 to 10, but stop when the number is 6.
for i in range(1,11):
    if i==6:
        break
    print(i)

#Print numbers from 1 to 10, but skip multiples of 3.
for n in range(1,11):
    if n%3==0:
        continue
    print(n)

#First even number
num=[1,3,5,8,9]
for i in num:
     if i%2==0:
         print(i)
         break

#LEVEL 2
#Print numbers from 1 to 20
for i in range(1,21):
#Skip even numbers
 if i%2==0:
  if i>15:
      break
  continue
#Stop completely if the number is greater than 15
 print(i)

#Password check
#Ask the user to enter a password repeatedly.
attempt=0
while attempt<3:
  Password=input("Enter the password: ")
  if Password==" ":
      print(" Password can't be empty.")
      continue
  if Password=="python123":
    print("Access granted")
    break
  else:
        print("Try again.")
  attempt+=1
else:
    print("To many trial.")
#Print a patterns
for i in range(1, 4):
    for j in range(1, 4):
      if j==2:
        break
      print(i, j)
#Pattern
for i in range(1,6):
    if i%2==0:
        print("**",end="")
    else:
        print("*",end="")
    print()

#LEVEL 4
# Prime checker
n=int(input("Enter a number: "))
if n<=1:
    print(" n is not prime")
else:
    for i in range(2,n):
      if n%i==0:
        print(" n is not prime")
        break
    else:
      print("n is prime")

#Search problem

nums = [4, 7, 9, 11, 5, 1]
target=2
for i in range(0,len(nums)):
  if nums[i]==target:
    print("Found")
    break
else:
    print("Not found")

#LEVEL 5: Advanced control flow
#First repeating element
nums = [3, 5, 2, 5, 1, 2]

#Find and print the first element that repeats.
for i in range(0,len(nums)):
    for j in range(i+1,len(nums)):
           if nums[i]==nums[j]:
              print(nums[i])
              break
    else:
        continue
    break

#Print pattern
for i in range(1,6):
    if i<=3:
        l=i
    else:
        l=6-i
    for j in range(1,l+1):
      print(j,end=" ")
    print()

#Number guessing game
secret_number=7
while True:
  n=float(input("Enter no.:"))
  if n==secret_number:
     print(n)
     break

  elif n<0:
    continue
  elif n>20:
    print("stop")
    break


