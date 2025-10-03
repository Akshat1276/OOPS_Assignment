"""
Session management class for user authentication state.
"""

class Session:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Session, cls).__new__(cls)
            cls._instance.current_user = None
        return cls._instance

    def login(self, user):
        self.current_user = user

    def logout(self):
        self.current_user = None

    def get_current_user(self):
        return self.current_user

    def __repr__(self):
        return f"Session(current_user={self.current_user})"
