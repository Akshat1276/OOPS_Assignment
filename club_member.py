"""
ClubMember hierarchy for role-based permissions.
"""

class ClubMember:
    def __init__(self, student, club):
        self.student = student
        self.club = club
        self.role = "member"

    def __repr__(self):
        return f"ClubMember(student={self.student.enrollment}, club={self.club.name}, role={self.role})"

class ClubManager(ClubMember):
    def __init__(self, student, club):
        super().__init__(student, club)
        self.role = "manager"

    def __repr__(self):
        return f"ClubManager(student={self.student.enrollment}, club={self.club.name})"

class ClubAdmin(ClubManager):
    def __init__(self, student, club):
        super().__init__(student, club)
        self.role = "admin"

    def __repr__(self):
        return f"ClubAdmin(student={self.student.enrollment}, club={self.club.name})"
