from new_student import Student

# student = Student(name="Edward", surname="agle")
# print(student)

try:
    student_1 = Student(name="Edward", surname="agle")
    print(student_1)
    # print(student.__dict__)
except TypeError as e:
    print(f"{type(e).__name__}: {e}")
