"""
Main CLI interface for Club Management System.
"""

from database import Database
from session import Session
from student import Student
from club import Club
from assignment import Assignment
from submission import Submission
from club_member import ClubMember, ClubManager, ClubAdmin

# Sample data for demonstration

db = Database()
session = Session()

def print_menu():
    print("\n--- Club Management System ---")
    print("1. Register Student")
    print("2. Login")
    print("3. List Clubs")
    print("4. Create Club")
    print("5. Delete Club")
    print("6. Join Club")
    print("7. Leave Club")
    print("8. List Club Members")
    print("9. Assign Role")
    print("10. List Students")
    print("11. Create Assignment")
    print("12. Submit Assignment")
    print("13. View Submissions")
    print("14. Edit Assignment")
    print("15. Edit Submission")
    print("16. Logout")
    print("0. Exit")

def register_student():
    enrollment = input("Enter enrollment number: ")
    name = input("Enter name: ")
    password = input("Enter password: ")
    student = Student(enrollment, name, password)
    db.students.append(student)
    print("Student registered successfully.")

def login():
    enrollment = input("Enter enrollment number: ")
    password = input("Enter password: ")
    for i in range(len(db.students)):
        student = db.students[i]
        if student.enrollment == enrollment and student.password == password:
            session.login(student)
            print(f"Logged in as {student.name}.")
            return
    print("Invalid credentials.")

def list_clubs():
    print("\nAvailable Clubs:")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        print(f"- {club.name}: {club.description}")
    if len(db.clubs) == 0:
        print("No clubs available.")

def join_club():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    club_name = input("Enter club name to join: ")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        if club.name == club_name:
            member = ClubMember(user, club)
            club.members.append(member)
            print(f"Joined club {club.name}.")
            return
    print("Club not found.")

def create_club():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    name = input("Enter club name: ")
    description = input("Enter club description: ")
    for i in range(len(db.clubs)):
        if db.clubs[i].name == name:
            print("Club already exists.")
            return
    club = Club(name, description)
    db.clubs.append(club)
    print(f"Club '{name}' created.")
def delete_club():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    name = input("Enter club name to delete: ")
    for i in range(len(db.clubs)):
        if db.clubs[i].name == name:
            db.clubs.remove(i)
            print(f"Club '{name}' deleted.")
            return
    print("Club not found.")

def list_club_members():
    name = input("Enter club name to list members: ")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        if club.name == name:
            print(f"Members of {name}:")
            for j in range(len(club.members)):
                member = club.members[j]
                print(f"- {member.student.name} ({member.role})")
            if len(club.members) == 0:
                print("No members yet.")
            return
    print("Club not found.")

def leave_club():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    club_name = input("Enter club name to leave: ")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        if club.name == club_name:
            for j in range(len(club.members)):
                member = club.members[j]
                if member.student.enrollment == user.enrollment:
                    club.members.remove(j)
                    print(f"Left club {club.name}.")
                    return
            print("You are not a member of this club.")
            return
    print("Club not found.")

def assign_role():
    club_name = input("Enter club name: ")
    enrollment = input("Enter student enrollment to assign role: ")
    role = input("Enter role (member/manager/admin): ")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        if club.name == club_name:
            for j in range(len(club.members)):
                member = club.members[j]
                if member.student.enrollment == enrollment:
                    if role == "manager":
                        club.members[j] = ClubManager(member.student, club)
                    elif role == "admin":
                        club.members[j] = ClubAdmin(member.student, club)
                    else:
                        club.members[j] = ClubMember(member.student, club)
                    print(f"Role updated to {role} for {member.student.name}.")
                    return
            print("Student not a member of this club.")
            return
    print("Club not found.")

def list_students():
    print("\nRegistered Students:")
    for i in range(len(db.students)):
        student = db.students[i]
        print(f"- {student.name} ({student.enrollment})")
    if len(db.students) == 0:
        print("No students registered.")

def create_assignment():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    club_name = input("Enter club name for assignment: ")
    for i in range(len(db.clubs)):
        club = db.clubs[i]
        if club.name == club_name:
            title = input("Enter assignment title: ")
            description = input("Enter assignment description: ")
            due_date = input("Enter due date: ")
            assignment = Assignment(title, description, due_date)
            club.assignments.append(assignment)
            db.assignments.append(assignment)
            print(f"Assignment '{title}' created for club {club.name}.")
            return
    print("Club not found.")

def submit_assignment():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    assignment_title = input("Enter assignment title to submit: ")
    for i in range(len(db.assignments)):
        assignment = db.assignments[i]
        if assignment.title == assignment_title:
            content = input("Enter submission content: ")
            submitted_on = input("Enter submission date: ")
            submission = Submission(user.enrollment, assignment_title, content, submitted_on)
            assignment.submissions.append(submission)
            db.submissions.append(submission)
            print("Submission successful.")
            return
    print("Assignment not found.")

def view_submissions():
    assignment_title = input("Enter assignment title to view submissions: ")
    for i in range(len(db.assignments)):
        assignment = db.assignments[i]
        if assignment.title == assignment_title:
            print(f"Submissions for '{assignment_title}':")
            for j in range(len(assignment.submissions)):
                sub = assignment.submissions[j]
                print(f"- {sub.student_enrollment}: {sub.content} (on {sub.submitted_on})")
            if len(assignment.submissions) == 0:
                print("No submissions yet.")
            return
    print("Assignment not found.")

def edit_assignment():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    assignment_title = input("Enter assignment title to edit: ")
    for i in range(len(db.assignments)):
        assignment = db.assignments[i]
        if assignment.title == assignment_title:
            # Only allow edit if user is manager or admin in the club
            for j in range(len(db.clubs)):
                club = db.clubs[j]
                for k in range(len(club.assignments)):
                    if club.assignments[k].title == assignment_title:
                        for m in range(len(club.members)):
                            member = club.members[m]
                            if member.student.enrollment == user.enrollment and member.role in ["manager", "admin"]:
                                assignment.description = input("Enter new description: ")
                                assignment.due_date = input("Enter new due date: ")
                                print("Assignment updated.")
                                return
                        print("Permission denied: Only manager/admin can edit.")
                        return
            print("Assignment not found in any club.")
            return
    print("Assignment not found.")

def edit_submission():
    user = session.get_current_user()
    if not user:
        print("Please login first.")
        return
    assignment_title = input("Enter assignment title for submission: ")
    for i in range(len(db.assignments)):
        assignment = db.assignments[i]
        if assignment.title == assignment_title:
            for j in range(len(assignment.submissions)):
                sub = assignment.submissions[j]
                if sub.student_enrollment == user.enrollment:
                    sub.content = input("Enter new submission content: ")
                    sub.submitted_on = input("Enter new submission date: ")
                    print("Submission updated.")
                    return
            print("No submission found for you.")
            return
    print("Assignment not found.")

def logout():
    session.logout()
    print("Logged out.")

def main():
    # Add sample clubs
    if len(db.clubs) == 0:
        db.clubs.append(Club("IMG", "Information Management Group"))
        db.clubs.append(Club("SDS", "Software Development Section"))
        db.clubs.append(Club("MDG", "Mobile Development Group"))
        db.clubs.append(Club("DSG", "Design Group"))
    while True:
        print_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            register_student()
        elif choice == "2":
            login()
        elif choice == "3":
            list_clubs()
        elif choice == "4":
            create_club()
        elif choice == "5":
            delete_club()
        elif choice == "6":
            join_club()
        elif choice == "7":
            leave_club()
        elif choice == "8":
            list_club_members()
        elif choice == "9":
            assign_role()
        elif choice == "10":
            list_students()
        elif choice == "11":
            create_assignment()
        elif choice == "12":
            submit_assignment()
        elif choice == "13":
            view_submissions()
        elif choice == "14":
            edit_assignment()
        elif choice == "15":
            edit_submission()
        elif choice == "16":
            logout()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
