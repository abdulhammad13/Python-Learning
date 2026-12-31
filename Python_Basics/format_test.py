import math
import sys
students = [{"name": "Abdul", "marks": [90, 85, 95]}, {
    "name": "Ali", "marks": [78, 88, 82]}, {"name": "Sara", "marks": [95, 92, 98]}]


def calculate_average(marks):
    total = sum(marks)
    average = total/len(marks)
    return (average)


def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    else:
        return "C"


def generate_report(students):
    print("STUDENT PERFORMANCE REPORT")
    print("="*35)
    for student in students:
        average = calculate_average(student["marks"])
        grade = get_grade(average)
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}")
        print(f"Average: {average:.2f}")
        print(f"Grade: {grade}")
        print("-"*35)


generate_report(students)
