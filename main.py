from calculator import (
    calculate_total,
    calculate_average,
    calculate_percentage,
    calculate_grade,
    check_result,
    find_highest,
    find_lowest
)

print("=" * 45)
print("       STUDENT MARKS CALCULATOR")
print("=" * 45)

# Student details
name = input("\nEnter Student Name: ")
roll_no = input("Enter Roll Number: ")

subjects = ["Python", "Java", "DBMS", "Artificial Intelligence", "Mathematics"]

marks = []

# Enter marks
print("\nEnter marks out of 100:")

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))

            if mark < 0 or mark > 100:
                print("Please enter marks between 0 and 100.")
            else:
                marks.append(mark)
                break

        except ValueError:
            print("Invalid input! Please enter a number.")

# Calculations
total = calculate_total(marks)
average = calculate_average(total, len(subjects))
percentage = calculate_percentage(total, 500)
grade = calculate_grade(percentage)
result = check_result(marks)
highest = find_highest(marks)
lowest = find_lowest(marks)

# Display Marksheet
print("\n")
print("=" * 45)
print("              STUDENT MARKSHEET")
print("=" * 45)

print("Student Name :", name)
print("Roll Number  :", roll_no)

print("-" * 45)
print("SUBJECT                     MARKS")
print("-" * 45)

for subject, mark in zip(subjects, marks):
    print(f"{subject:<28} {mark:>6.1f}")

print("-" * 45)

print("Total Marks  :", total, "/ 500")
print("Average      :", round(average, 2))
print("Percentage   :", round(percentage, 2), "%")
print("Highest Mark :", highest)
print("Lowest Mark  :", lowest)
print("Grade        :", grade)
print("Final Result :", result)

print("=" * 45)
print("       THANK YOU!")
print("=" * 45)