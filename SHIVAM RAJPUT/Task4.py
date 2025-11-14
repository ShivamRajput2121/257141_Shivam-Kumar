#Task
#Create a function tae random value using random module
#check of the value is positive or negative and print it
#check if the value is divisible with 5 or not and print it 
#check if the number is even or odd

print("Enter any Number:")
num=int(input())
if num>0:
    print("number is positive")
else:
    print("number is negative")    
if num%5==0:
    print("number is divisible by 5")
else:
    print("number is not divisible by 5")
if num%2==0:
    print("number is even")
else:
    print("number is odd")

    