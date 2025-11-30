class Student:
    total_students = 0   # class variable

    def __init__(self, name, marks):
        # validate marks using static method
        if self.is_valid_marks(marks):
            self.name = name
            self.marks = marks
            Student.total_students += 1
        else:
            raise ValueError("Invalid marks!")

    # Instance method
    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

    # Static method
    @staticmethod
    def is_valid_marks(marks):
        return 0 <= marks <= 100

    # Class method (factory)
    @classmethod
    def from_string(cls, data_str):
        name, marks = data_str.split('-')
        return cls(name, int(marks))

    # Class method (access class variable)
    @classmethod
    def get_total_students(cls):
        return cls.total_students
