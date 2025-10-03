"""
Club entity class for Club Management System.
"""

from vector import Vector

class Club:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.members = Vector()
        self.assignments = Vector()

    def __repr__(self):
        return f"Club(name={self.name})"
