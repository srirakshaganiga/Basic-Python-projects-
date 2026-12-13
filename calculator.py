# Student Marks Calculator Functions

def calculate_total(marks):
    return sum(marks)


def calculate_average(total, subjects):
    return total / subjects


def calculate_percentage(total, maximum):
    return (total / maximum) * 100


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 35:
        return "D"
    else:
        return "F"


def check_result(marks):
    for mark in marks:
        if mark < 35:
            return "FAIL"
    return "PASS"


def find_highest(marks):
    return max(marks)


def find_lowest(marks):
    return min(marks)