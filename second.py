# Take input from user
marks = float(input("Enter your marks:"))
grade = ""
message = ""

if marks >= 90:
    grade = "A+"
    message = "Excellent! Keep up the outstanding work!"
elif marks >= 80:
    grade = "A"
    message = "Great job! You're doing very well!"
elif marks >= 70:
    grade = "B"
    message = "Good effort! Keep improving!"
elif marks >= 60:
    grade = "C"
    message = "Nice try! Focus a bit more and you can do even better!"
elif marks >= 50:
    grade = "D"
    message = "You passed! Keep working hard!"
else:
    grade = "F"
    message = "Don't give up! Learn from mistakes and try again!"

# Display the result
print(f"\nYour Grade: {grade}")
print(message)
