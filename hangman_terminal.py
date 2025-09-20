import random
words = ["computer","comuflage","imposible","avengers","creativity","quantity","qulaitivity","Payment","Passwords","Personal","torrfin","ascelard","elvi","iris","erenheld","canute","thoras","ervin"]
unknown = random.choice(words)
to_replace = "-"*len(unknown)
chance = 7
print("welcome to hangman game\nguess the word")
while chance > 0 and "-" in to_replace:
    print(to_replace)
    inp = input(">>")
    if inp in unknown:
        for a in range(len(unknown)):
            if unknown[a]==inp:
                to_replace = to_replace[0:a]+inp+to_replace[a+1:]
    else:
        print("the given char is not in word")
        chance -= 1
    
    print(f"the chances remain are {chance}")

print(f"your word is {unknown}")
if chance==0:
    print("""you lost the game
better luck next time""")
else:
    print(f"""You won the game|
your word was {to_replace}""")

