#Class SN: B22 Mini project1.
#Project Specification
#THis Program must:
#1. Ask the user for three test scores (each between 0 an 100).
#2. validate that each score is a number and within range - if invalid, keep asking asking until valid.
#3. calculate the average of the three scores.
#4. determine if the student passed (average >= 50) or failed ( average < 50).
#5 print a clearly formatted summary showing all three score, the average , and the the pass/fail result.
#Bonus: aad an outer loop to process multiple students (ask "Another student? (y/n)")

def get_score(score_num):
    while True:
        try:
            score = float(input(f"Enter score {score_num} (0-100): "))
            if 0 <= score <= 100:
                return score
            else:
                print("score must be between 0 and 100. please try again.)")
        except ValueError:
            print("Invalid input. please enter a valid number.")  #this notifies user of invalid input if user enters a  non-numeric value. 
            #the loop will continue until a valid score is entered.

def get_scores():
    print("Welcome to the Student Score Analyzer!")
    
    score1 = get_score(1)
    score2 = get_score(2)
    score3 = get_score(3)
    return score1, score2, score3
#this returns the three valid scores entered by the user, #
# which can then be used for further processing in the main loop.

#wrap everything in a loop to process multiple students
while True:
    score1, score2, score3 = get_scores()
    # calculate average
    average = (score1 + score2 + score3) / 3

    # determine pass/fail
    if average >= 50:
        result = "Passed"
    else:
        result = "Failed"

    # print summary
    print("\n--- Student Score Summary ---")
    print(f"Score 1: {score1}")
    print(f"Score 2: {score2}")
    print(f"Score 3: {score3}")
    print(f"Average: {average:.2f}")
    print(f"Result: {result}")
    if average >= 85:
        print("Excellent performance!")
    elif average >= 70:
        print("Good job! Keep it up.")
    elif average < 50:
        print("You can do better.")

    # ask if another student
    another = input("\nAnother student? (y/n): ").lower()
    if another != 'y':
        break
print("Thank you for using the Student Score Analyzer. Goodbye!")
