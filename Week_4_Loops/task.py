Number_of_Student = int(input("How many students do you have? "))
student_name = []
student_grade = []
count = 0 
while count < Number_of_Student:
    name = input("What is the naame of the student? ")
    student_name.append(name)
    grade = int(input(f"What is {name} grade? "))
    student_grade.append(grade)
    count += 1
#Average grade of students
total_grade = 0
for each_grade in student_grade:
    total_grade += each_grade 

average = total_grade / Number_of_Student
print(f"The average grade of my students are {average}")

#Determine pass and fail status
for i in range(Number_of_Student ):
    if student_grade[i] <= 80:
        print(f" {student_name[i]} failed with score {student_grade[i]} ")
    else:
        print(f" {student_name[i]} passed with score {student_grade[i]} ")
