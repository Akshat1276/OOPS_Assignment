"""
Singleton Database class for centralized data storage.
"""

from vector import Vector
from student import Student
from club import Club
from assignment import Assignment
from submission import Submission

class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.students = Vector()
            cls._instance.clubs = Vector()
            cls._instance.assignments = Vector()
            cls._instance.submissions = Vector()
        return cls._instance

    def __repr__(self):
        return f"Database(students={len(self.students)}, clubs={len(self.clubs)}, assignments={len(self.assignments)}, submissions={len(self.submissions)})"
