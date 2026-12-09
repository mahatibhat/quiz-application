questions=[
    {
        "question":"What does HTML stand for?",
        "options":[
            "A.HyperText Markup Language",
            "B.HighText Machine Language",
            "C.Hyper Transfer Markup Language",
            "D.Home Tool Markup Language"
        ],
        "answer":"A"
    },
    {
        "question":"Which keyword defines a function in Python?",
        "options":[
            
                "A.function",
                "B.define",
                "C.def",
                "D.func"
            
        ],
        "answer":"C"
    },
    {
        "question":"Which language is used to style websites?",
        "options":[
            "A.Python",
            "B.CSS",
            "C.SQL",
            "D.C"
        ],
        "answer":"B"
    },
    {
        "question":"Which data type stores True or False?",
        "options":[
            "A.Integer",
            "B.String",
            "C.Float",
            "D.Boolean"
        ],
        "answer":"D"
    },
    {
        "question":"Which functions returns the length of a list?",
        "options":[
            "A.len()",
            "B.size()",
            "C.count()",
            "D.length()"
        ],
        "answer":"A"
    }
]
def start_quiz():
    score=0
    print("\n=====COMPUTER SCIENCE QUIZ=====")
    for i,q in enumerate(questions,1):
        print(f"\nQuestion{i}:{q['question']}")
        for option in q["options"]:
            print(option)
        while True:
            answer=input("Your answer:").strip().upper()
            if answer in ["A","B","C","D"]:
                break
            print("Please enter A,B,C or D.")
        if answer==q["answer"]:
            print("Correct!")
            score+=1
        else:
            print("Incorrect!")
            print("Correct answer:",q["answer"])
    percentage=score/len(questions)*100
    print("\n====QUIZ RESULT====")
    print(f"Score:{score}/{len(questions)}")
    print(f"Percentage:{percentage:.2f}%")
    if percentage>=80:
        print("Excellent performance!")
    elif percentage>=60:
        print("Good Job!")
    else:
        print("Keep practising!")
while True:
    start_quiz()
    again=input("\nRetake the quiz?(yes/no):").lower()
    if again!="yes":
        break
print("Thankyou for playing!")
input("\nPress Enter to exit...")


