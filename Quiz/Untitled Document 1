def main():
    print("Welcome To the Quiz\n")
    score=0
    for Q in Subject1:
        print(Q["Question"])
        for O in Q["Options"]:
            print(O)
        Answer=input("What is Your Answer (A, B, C or D): ").upper()
        if Answer==Q["Correct"]:
            print("Great! Your answer is correct.\n")
            score+=1
            print(f"you got: {score} points")
        else:
            A=Q["Correct"]
            print(f"No, You are wrong {A} is the correct answer.\n")
            print(f"you got: {score} points")
    print(f"Your total score is: ",score)
main()
