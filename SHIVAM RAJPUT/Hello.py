age = int(input("Enter your age:"))

if age >= 18 and age<=100:
    print("You are eligible to vote.")
else:
    print("You are not eligible.")
    
#list : are used to store the multiple values in the single variable

# a=["Rachit", "Alok", "Shivam",12]
# print(type(a))

#Tuples: are used to store the multiple values in  the single variable but tuples are immutable 

# a=(1,"Rachit","abc","que")
#print(a[:3])

#sets: are used to store the multiple values in the single variable but sets are unordered and unindexed

# a=(1,2,2,2,"Rachit","Vaishnavi")
# print(a)
#Dictionary: are used to store the multiple value in the single variable in key:value pair

a={"Name":"Rachit","Age":21,"College":"ABC"}
print(a["NAme"])