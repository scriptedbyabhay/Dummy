score = int(input("Enter your exam score: "))
attendance = float(input("Enter your attendance percentage: "))

if score >= 40 and attendance >= 75:
    print("Congratulations! You passed the exam.")
else:
    print("Failed! Better luck next time.")