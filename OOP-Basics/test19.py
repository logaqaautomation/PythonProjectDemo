# has a type relationship

class Python:
    courseDuration = 20
    courseTiming = "8 am to 9 am"
    courseDays = "Weeekdays"


class Course:
    pythonCourse = Python()

print(Course.pythonCourse.courseDays)

#Course has Python => has a relationship