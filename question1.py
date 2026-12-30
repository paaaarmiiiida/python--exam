class Course:
    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    def enroll(self, name):
        if len(self.students) >= self.capacity:
            print("The course is full.")
        elif name in self.students:
            print(f"{name} is already enrolled.")
        else:
            self.students.append(name)
            print(f"{name} enrolled successfully.")

    def get_status(self):
        count = len(self.students)
        return {
            "enrolled": count,
            "remaining": self.capacity - count,
            "percentage": count / self.capacity * 100 if self.capacity else 0
        }

    def __str__(self):
        return (f"Course: {self.title} | Instructor: {self.instructor} | "
                f"Students: {len(self.students)}")

    def __gt__(self, other):
        return len(self.students) > len(other.students) >len(other.students)

course1 = Course("Python", "Dr. Ahmadi", 5)
course2 = Course("Java", "Dr. Rezaei", 3)

for name in ["Ali", "Sara", "Reza"]:
    course1.enroll(name)

for name in ["Maryam", "Hossein"]:
    course2.enroll(name)

print(course1)
print(course1.get_status())
print(course2)
print(course2.get_status())

if course1 > course2:
    print(f"{course1.title} has more students.")
elif course2 > course1:
    print(f"{course2.title} has more students.")
else:
    print("Both courses have the same number of students.")
