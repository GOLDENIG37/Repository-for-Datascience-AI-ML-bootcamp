# Ask the teacher for the number of students
# For each student
# Ask for the student's name
#Ask for their score
#Check if each score is valide between 0 and 100
# Calculate the average of all scores
# Tell the teacher to know who passed >=60 or who failed <60
# The class average 
#The highest and lowest score

print("")
print("---------------------------------------------")
print("")
print("""
    Students Grades Tracker Project
    Author: Golden Ibekwe
    Description: A program that tracks students grades, calculates class average, and identifies who passed and who failed
    """) 
print("")
print("---------------------------------------------")
print("")

# Ask how many students
num_students = int(input("How many students do you want to grade"))

#Initialize every 
total_score = 0
passed_students = []
failed_students = []

for num in range(num_students):
    print(f"\n--- Student {num + 1} ---")

    #Get the student name
    student_name = input("Enter student name: ")
    student_grade = float(input(f"Enter {student_name} grade:  "))

    while student_grade < 0 or student_grade > 100:
        print(f"The grade for {student_name} is invalid, enter a score between 0 and 100")
    student_grade = float(input(f"Please enter the correct grade for {student_name}"))
    
    print("Score recorded")

    total_score = total_score + student_grade
    print("The total score is", total_score)

    if student_grade >= 60:
        passed_students.append((student_name, student_grade))
    else:
        failed_students.append((student_name, student_grade))

class_average = total_score / num_students

    # if student_grade >= 80:
    #  print(f"{student_name} is an A student")
    # elif student_grade >= 70 and student_grade < 80:
    #     print(f"{student_name} is a B student")
    # elif student_grade >=60 and student_grade < 70:
    #     print(f"{student_name} is a C student")
    # else:
    #     print(f"{student_name} would have to repeat class because of a poor result")
