# #Rules 

# password = input("Enter a password: ")

# min_length = len(password) >= 8
# has_upper = password.lower() != password
# print("has_upper", has_upper)
# print("min_length", min_length)


score = input("Enter your score () to 200): ")

if score.isnumeric():
    score = int(score)

    if score >= 100:
        print("Exceptional")
    elif score >= 85 and score < 100:
        print("Grade A")
    elif score >= 70 and score < 85:
        print("Grade B")
    elif score >= 55 and score < 70:
        print("Grade C")
    elif score >= 45 and score < 55:
        print("Grade D")
else:
    print("Enter a valid number")