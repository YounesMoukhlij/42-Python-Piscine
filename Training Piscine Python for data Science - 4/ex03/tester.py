from new_student import Student

student = Student(name="Edward", surname="agle")
print(student)
try:
    Student(name="Edward", surname="agle", id="toto")
except TypeError as error:
    print(f"TypeError: {error}")
