# students = []
# studdent_name =""

# while studdent_name !=  "Done":
#     studdent_name = input("What is your name: ")
#     if studdent_name != "Done":
#         students.append(studdent_name)
# print(students)





students_grade = []
students_name =[]
Students_Number = int(input("How many students do you have: "))
count = 0
while count < Students_Number:
    name = input("What is your name: ")
    students_name.append(name)
    grade = int(input(f"What is {name} grade: "))
    students_grade.append(grade)
    count +=1

grades = 0
for each_grade in students_grade:
    grades += each_grade

average = grades / Students_Number
print(f"The average grade of my students are {average}")

for i in range(Students_Number):
    if students_grade[i] >= 60:
        print(f"Greetings {students_name[i]} you passed with a score of {students_grade[i]} out of 100")
    else:
        print(f"Greetings {students_name[i]} you failed with a score of {students_grade[i]} out of 100")