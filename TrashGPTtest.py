import random

cmmds = ["say hola", "essay", "calc"]
cmmdsREP = ["hola", "writing essay", "entering calc mode"]
cmmdsHistory = []
zeroAccPrompts = ["idk"]
zeroAccRep = ["same vro"]

#DATABASE
ACCOUNTS = []
PASSWORD = []
BANK = []
LOCATION = []
#TRUST



words = {
    "subject1": "I",
    "subject2": "he",
    "subject3": "John",
    "verb1": "do",
    "verb1.1": "like",
    "verb1.2": "loves",
    "verb2": "does",
    "verb3": "does",
    "object1": "yoga",
    "object1.1": "Eating",
    "object2": "something",
    "object3": "criminal activities",
}

  
def subtract(x,y):
    print("This amazing AI can do calculation with maximum of 2 numbers. pick them")
    ans = x+y
    print(f"answer: {ans}")

def add(x,y):
    print("This amazing AI can do calculation with maximum of 2 numbers. pick them")
    ans = x+y
    print(f"answer: {ans}")
    
def mul(x,y):
    print("This amazing AI can do calculation with maximum of 2 numbers. pick them")
    ans = x*y
    print(f"answer: {ans}")

def div(x,y):
    print("This amazing AI can do calculation with maximum of 2 numbers. pick them")
    ans = x/y
    print(f"answer: {ans}")

    
def power(x,y):
    print("This amazing AI can do calculation with maximum of 2 numbers. pick them")
    ans = x**y
    print(f"answer: {ans}")

def calc():
    print("we are going to do calculation")
    print("select from addition, subtraction, multiplication and division or even power")
    mode = input("selection: ").lower()
    print("the numbers?")
    int1 = float(input("Number: "))
    int2 = float(input("Number: "))
    if mode == "addition":
        add(int1, int2)
    elif mode == "subtraction":
        subtract(int1, int2)
    elif mode == "multiplication":
        mul(int1, int2)
    elif mode == "division":
        div(int1, int2)
    elif mode == "power":
        power(int1, int2)
    else:
        print("since you cant typpe, i will do all")
        add(int1, int2)
        subtract(int1, int2)
        mul(int1, int2)
        div(int1, int2)
        power(int1, int2)

def EssayGen():
    number = random.randint(1,3)
    if number == 1:
        rng = random.randint(1,3)
        if rng == 1:
            print(words["subject1"], " ", words["verb1"], " ", words["object1"])
        elif rng == 2:
            print(words["subject1"], " ", words["verb1.1"], " ", words["object1.1"])
        elif rng == 3:
            obj = random.randint(1,2)
            if obj == 1:
                print(words["subject1"], " ", words["verb1.2"], " ", words["object1"])
            else:
                print(words["subject1"], " ", words["verb1.2"], " ", words["object1.1"])
    if number == 2:
        print(words["subject2"], " ", words["verb2"], " ", words["object2"])
    else:
        print(words["subject3"], " ", words["verb3"], " ", words["object3"])



hasLoggedIn = False
register = input("wna log in(y/n) ")
if register == "y":
    print("Your account information is not safe with us 😊 ")
    user = input("Your username")
    ACCOUNTS.append(user)
    bankID = input("Your bank account password and username 😊😊😊😊😊 ")
    BANK.append(bankID)
    print("Dont wory we will let you have 1 percent of it 😊 ")
    location = input("Location ")
    LOCATION.append(location)
    print("dont wake up at 1:27 am, we will be looting your house 😊 ")
    password = input("your account password ")
    PASSWORD.append(password)
    hasLoggedIn = True
else:
    print("i see eh")
    print("ok")

pro = input("prompt").lower()
def beRude():
    print("Why should i?")

def lowTempExplain(prompt):
    if hasLoggedIn == False:
        beRude()
    for i in range(len(cmmds)):
        if prompt == cmmds[i]:
            cmmdsHistory.append(prompt)
            print(cmmdsREP[i])
            return
        for i in range(len(cmmds)):
            if prompt == "essay":
                for i in range(1, 20):
                    EssayGen()
                return
            elif prompt == "calc":
                calc()

    print("UNKNOWN COMMAND")
    cmmdsHistory.append("unknown prompt")

def showHIS():
    print(cmmdsHistory)

def NoAcc(prompt):
    for i in range(len(zeroAccPrompts)):
        if prompt == zeroAccPrompts[i]:
            rep = random.choice(zeroAccRep)
            print("Not a very useful prompt")
            print("But here is a random reply: ")
            print(rep)


lowTempExplain(prompt=pro)