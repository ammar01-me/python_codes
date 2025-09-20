questions = {"Q1. who is president of india":["A. N modi","B. R gandhi", "C. j nehru", "D. A yadav"],
"Q2. national anthem of india":["A. lap pe aati hai dua","B. vahde mathram", "C. jana gana mana", "D. sare jahan se accha"],
"Q3. India's top most smartphone selling brand":["A. xiomi","B. samsung", "C. apple", "D. vivo"],
"Q4. best programming language for Ai":["A. pyhton","B. java", "C. cpp", "D. rust"],
"Q5. main charecter of vinland saga is":["A. canute","B. thoras", "C. elvi", "D. torrfin"]}
answer = ["A","C","B","A","D"]

def checkinput(i):
    list_of_alpha =["A", "B", "C", "D"]
    if i in list_of_alpha:
        return True
    else:
        return False

print("lets start the quiz game")
score = 0
score_no = 0
for key,value in questions.items():
    print(key)
    for a in range(4):
        print(value[a])
    i = input("-->")
    if checkinput(i.capitalize()):
        if answer[score_no]==i.capitalize():
            score += 1
            score_no += 1
        else:
            score_no += 1
    else:
        print("please enter the valid option")

print(f"Your score is {score}")