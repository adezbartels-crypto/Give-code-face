# Quiz game

#The code asks for the user's name and introduces the quiz's topic.
print("Hello enter your name to begin the quiz on Operating Systems - Storage Management.")
name = input("What is your name?: ")
print("Answer true or false to the following questions")

#Setting the score to 0, its increment/decrement depends on the answer given.
score = 0

#Dictionary contains questions and answers (key,value).
questions = {'1. Every application installed on a computer is part of the operating system.: ': 'false',
             '2. RAM is an example of secondary storage.: ': 'false',
             '3. The operating system allocates storage resources to different programs.:': 'true',
             '4. The OS manages user accounts and access permissions.: ': 'true',
             '5. The operating system has no role in computer security.: ': 'false'
             }

#Conditional statements (for loop iterates through each question and their answer in the 'questions').
#questions puts the question in the variable 'question' this is the key of the dictionary. answers is the value of the dictionary, so the values true/false are stored in the variable answers
for questions, answers in questions.items():
    print(questions)
  #Correct answer means score +1
    ans = input('Your answer: ')
    if ans == answers:
        score += 1
        print(f"Correct! {score}/5")
  #Incorrect answer/blank means nothing is added to the score.
    elif ans == "":
        print(f"Sorry, you didn't answer the question. {score}/5")
    else:
        score + 0
        print(f"Incorrect! {score}/5")

#Converts score to percentage
score = int(score / 5 *100)

#Shows the score as a percentage and indicates quiz completion.
print(f"Thank you {name} for completing the quiz. You got {score}%")
