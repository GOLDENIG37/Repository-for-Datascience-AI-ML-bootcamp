# input for number of student
# for loop working with input
# Enter student name
# Enter student score
# Append the student name and the student score to a list
#Check if the score is valid between 0 and 100, we use a while loop
#if the score is valid proceed, else we enter the score again
#calculate average score
#calculate highest score
#if score is higher than or equal to 60, student passed
#if the score is less that 60 student failed
#append students that passed to a list
#append students that failed to a list
#print students that passed
#print students that failed
#print highest 
#print lowest
#print average

no_ofstudents = int(input("How many students are in your class: "))
student_list = []
score_list = []
passed_students = []
failed_students = []

for student in range(no_ofstudents):
    student_name = input("Enter Student name: ")
    student_score = int(input("Enter Student score: "))

    while student_score not in range(0, 101):
        print("Invalid score")
        student_score = int(input("Enter Student score: "))

    student_info = [student_name, student_score]
    student_list.append(student_info)



    if student_score < 60:
        failed_students.append(student_info)
    else:
        passed_students.append(student_info)
# print(student_list)

    score_list.append(student_score)

    total_score = sum(score_list)
    average_score = total_score / len(score_list)
    highest_score = max(score_list)
    lowest_score = min(score_list)

student_list.append(student_info)

