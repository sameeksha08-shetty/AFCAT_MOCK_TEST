import random
from questions import questions, maths, english, gk

print("AFCAT MOCK TEST SYSTEM (FULL PROJECT)")

name = input("Enter your name: ")
print("Hello", name)

score = 0

# QUIZ START
for section, qlist in questions:
    print("\n===== SECTION:", section, "=====")
    random.shuffle(qlist)

    for q in qlist:
        print("\n", q["question"])

        for opt in q["options"]:
            print(opt)

        ans = input("Enter answer (A/B/C/D): ")

        # REAL AFCAT MARKING
        if ans.strip().upper() == q["answer"]:
            print("Correct! +3")
            score += 3
        else:
            print("Wrong! -1")
            score -= 1

# FINAL RESULT
total_questions = len(maths) + len(english) + len(gk)
max_score = total_questions * 3

print("\nTEST COMPLETED")
print("Name:", name)
print("Score:", score, "/", max_score)

percentage = (score / max_score) * 100
print("Percentage:", percentage)

if percentage >= 60:
    print("Result: PASS")
else:
    print("Result: FAIL")

# SAVE RESULT
file = open("result.txt", "a")
file.write(name + " - " + str(score) + "/" + str(max_score) + "\n")
file.close()

print("Result saved successfully!")