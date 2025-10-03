"""
Submission entity class for Club Management System.
"""

class Submission:
    def __init__(self, student_enrollment: str, assignment_title: str, content: str, submitted_on: str):
        self.student_enrollment = student_enrollment
        self.assignment_title = assignment_title
        self.content = content
        self.submitted_on = submitted_on

    def __repr__(self):
        return f"Submission(student={self.student_enrollment}, assignment={self.assignment_title})"
