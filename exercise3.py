
# Create a program capable of Displaying questions to the user like KBC.
# Use List data type to store the questions and their corret answers.
# Display the final amount the person is taking home after playing the game.

question = [
    "1. What is the capital of India?",
"2. Who is known as the Father of the Nation?",
"3. Which planet is known as the Red Planet?",
"4. Who invented Python?",
"5. How many days are there in a leap year?"
]

answers = [
    "delhi",
"mahatma gandhi",
"mars",
"guido van rossum",
"366"
]

price = [1000,5000,10000,50000,100000]
reward = 0

for i in range(len(question)):
    print(question[i])
    writeanswer = input("").strip().lower()
    if writeanswer==answers[i]:
        reward += price[i]
    else:
        print("Wrong answer")
        break

print("Your total reward is : ", reward)