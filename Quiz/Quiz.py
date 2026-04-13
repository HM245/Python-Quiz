select=input("select Your Subject: ")
if select=="Maths":
    from Maths import Paper1
    print("Maths is Selected")
else:
    Paper1=[]
    # print(f"Subject {select} is not available")
    from Maths import Paper2


def main():
    print("Welcome to the Quiz")
    score=0
    for Q in Paper1 or Paper2:
        print(Q["Question"])
        for O in Q["Options"]:
            print(O)
        Answer=input("Enter Your answer A, B, C or D: ").upper()
        print("\n")
        if Answer==Q["Correct"]:
            print("Yes! Your answer is correct\n")
            score+=1
            print(f"Your Score is: {score}\n")
        else:
            correct=Q["Correct"]
            print(f"Your answer is wrong the correct answer is {correct}\n")
            print(f"Your Score is: {score}\n")
    print(f"Wow You completed the Quiz \n Your total score is: {score}")
main()