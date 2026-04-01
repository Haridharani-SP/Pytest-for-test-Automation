class Student:
    def __init__(self, name, marks):
        if marks < 0:
            raise ValueError("Marks cannot be negative")
        self.name = name
        self.marks = marks

    def get_marks(self):
        return self.marks
