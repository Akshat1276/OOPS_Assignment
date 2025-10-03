"""
Assignment entity class for Club Management System.
"""

from vector import Vector

class Assignment:
    def __init__(self, title: str, description: str, due_date: str):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.submissions = Vector()

    def __repr__(self):
        return f"Assignment(title={self.title}, due_date={self.due_date})"
