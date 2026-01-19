# grade_calculator.py
# Grade calculator using if-elif-else

marks = input("Enter your marks (0 to 100): ")

if marks.isdigit():
    marks = int(marks)

    if marks >= 0 and marks <= 100:

        if marks >= 90:
            grade = "A+"
            message = "Excellent"
        elif marks >= 75:
            grade = "A"
            message = "Very Good"
        elif marks >= 60:
            grade = "B"
            message = "Good"
        elif marks >= 40:
            grade = "C"
            message = "Pass"
        else:
            grade = "F"
            message = "Fail"

        print("\nResult")
        print("Marks:", marks)
        print("Grade:", grade)
        print("Message:", message)

    else:
        print("Invalid marks! Enter between 0 to 100")

else:
    print("Invalid input! Enter numbers only")