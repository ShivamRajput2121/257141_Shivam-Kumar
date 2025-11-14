# Task
# Write a python code on book system make function and store the data in dictionary atleast five books
# user call the number of the book and that book need to be displayed

def book_system():
    books = {
        1:"Rich Dad Poor Dad",
        2:"Power Of 48 Laws",
        3:"Psychology Of Money",
        4:"Electrical Circuit",
        5:"The Rise Of HIndus"       
    }
    print("available books")
    num=int(input("enter :"))
    
    print("Enter the book number you want to see :")      
    
    if num in books:
        print(f"Book is {books[num]}")
    else:
        print("Not Available")
book_system()        

