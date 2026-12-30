# This program is a quiz which asks questions from the user
# and then gives an evaluation based on the answers

import sys

print('Welcome to the quiz program')

question = input('Do you want to play (answer yes or no)? ').lower()

# Keep asking until the user enters yes or no
while question != 'yes' and question != 'no':
    print('Try again')
    question = input('Do you want to play (answer yes or no)? ').lower()

# This IF statement is OUTSIDE the while loop
if question == 'yes':
    print('Okay, lets play')

    # Score variables
    correct_answer = 0
    incorrect_answer = 0

    # Q1
    print('Question 1:')
    question_1 = input('What does CPU stand for?: ').lower()

    if question_1 == 'central processing unit':
        print('Correct!')
        correct_answer += 1
    else:
        print('Incorrect!')
        incorrect_answer += 1

    # Q2
    print('Question 2:')
    question_1 = input('What does GPU stand for?: ').lower()

    if question_1 == 'graphics processing unit':
        print('Correct!')
        correct_answer += 1
    else:
        print('Incorrect!')
        incorrect_answer += 1

    # Q3
    print('Question 3:')
    question_1 = input('What does RAM stand for?: ').lower()

    if question_1 == 'random access memory':
        print('Correct!')
        correct_answer += 1
    else:
        print('Incorrect!')
        incorrect_answer += 1

    # Q4
    print('Question 4:')
    question_1 = input('What does PSU stand for?: ').lower()

    if question_1 == 'power supply unit':
        print('Correct!')
        correct_answer += 1
    else:
        print('Incorrect!')
        incorrect_answer += 1

    # Quiz results
    print('------------------------')
    print('QUIZ RESULTS')
    print('------------------------')

    print('Total questions: 4')
    print(f'Correct answers: {correct_answer}')
    print(f'Incorrect answers: {incorrect_answer}')
    print(f'FINAL Score: {correct_answer}/4')
    print(f'Percentage: {correct_answer * 100 / 4}%')

else:
    print('Okay BYEEE')
    sys.exit()