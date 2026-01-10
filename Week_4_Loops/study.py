# number = int(input("Enter a number: "))

# if number % 3 == 0 and number % 5 == 0:
#         print("Fizzbuzz")
# elif number % 5 == 0:
#         print("Buzz")
# elif number % 3 == 0:
#     print("Fizz")
# else:
#     print("Not divisible")
    











# number = int(input("Enter a number: "))

# if number / 3 == int(number / 3) and number / 5 == int(number / 5):
#     print("FizzBuzz")

# elif number / 3 == int(number / 3):
#     print("Fizz")

# elif number / 5 == int(number / 5):
#     print("Buzz")

# else:
#     print("Not")





correct_number = 5
my_guesses = 0

while my_guesses < 3:
    guess_input = int(input("Guess a number: "))
    my_guesses += 1

    if guess_input == correct_number:
        print("You guessed correctly")
else:
    print("You're out of guesses, goodluck next time")