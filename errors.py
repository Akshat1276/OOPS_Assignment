"""
Custom exception classes for the Club Management System.
These exceptions provide specific error handling for different scenarios.
"""

class BadFormatException(Exception):
    """Raised when input format is invalid."""
    pass


class InvalidPassword(BadFormatException):
    """Raised when password doesn't meet requirements."""
    def __init__(self):
        super().__init__("Password must be at least 8 characters long!")


class AlreadyMember(Exception):
    """Raised when trying to add an already existing member."""
    def __init__(self):
        super().__init__("User already member of the club!")


class NotMember(Exception):
    """Raised when trying to perform member operations on non-member."""
    def __init__(self):
        super().__init__("User is not a member of this club!")


class PermissionDenied(Exception):
    """Raised when user doesn't have permission for operation."""
    def __init__(self):
        super().__init__("You don't have permission to perform this action!")


class NoUserLoggedIn(Exception):
    """Raised when operation requires logged in user."""
    def __init__(self):
        super().__init__("No user is logged in!")


class StudentNotFound(Exception):
    """Raised when student is not found in database."""
    def __init__(self, enrollment: str):
        super().__init__(f"Student with enrollment {enrollment} not found!")


class ClubNotFound(Exception):
    """Raised when club is not found in database."""
    def __init__(self, name: str):
        super().__init__(f"Club '{name}' not found!")