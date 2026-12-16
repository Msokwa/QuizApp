print("Welcome to the quiz!")

score = 0

answer = input("What is the capital of France? ")

if answer.strip().lower() == "paris":
    print("Correct!")
    score = score+1

else:
    print("Not correct. The correct answer is Paris.")
print(f"You got {score} out of 1 point!")