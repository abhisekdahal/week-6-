import datetime

# Global variable
college_name = "Bhaktapur Multiple Campus"

start_date = "2025-05-01"

exams = [
    ("Python Programming", 0),
    ("Data Structures", 3),
    ("Database Systems", 6),
    ("Computer Networks", 10),
    ("Mathematics", 14),
]


def parse_date(date_str):
    """Converts a string into a datetime object."""
    return datetime.datetime.strptime(date_str, "%Y-%m-%d")


def get_exam_date(start_str, days):
    """Returns the exam date after adding the given number of days."""

    start = parse_date(start_str)
    exam_date = start + datetime.timedelta(days=days)

    return exam_date.strftime("%Y-%m-%d")


def print_schedule(start_str, exams):
    """Prints the complete exam schedule."""

    print("===================================")
    print(college_name)
    print("Exam Schedule")
    print("===================================")

    for subject, days in exams:
        exam_date = get_exam_date(start_str, days)
        print(f"{subject}: {exam_date}")


# Call the function
print_schedule(start_date, exams)