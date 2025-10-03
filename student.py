"""
Student entity class for Club Management System.
"""

class Student:
    def __init__(self, enrollment: str, name: str, password: str):
        self.enrollment = enrollment
        self.name = name
        self.password = password

    def __repr__(self):
        return f"Student(enrollment={self.enrollment}, name={self.name})"
