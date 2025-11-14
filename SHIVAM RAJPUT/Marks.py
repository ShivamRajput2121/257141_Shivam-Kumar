#Create a code for multi student Grades
#inside array multiple students marks store
#According to their particular number marks will be decided
#Hint : Use For loop and If else
a=(62,75,83,23,45,55,35,88,92,100)

students_marks = {"Rachit": 62, "Vaishnavi": 75, "shalni": 83, "Amit": 23, "Neha": 45, "Rahul": 55, "priya": 135, "Ankit": 88}
for student, marks in students_marks.items():
    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B+"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C" 
    else:
        grade = "F"
    print(f"{student} scored {marks} and grade {grade},")
   