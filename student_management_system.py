import json
import os
import re
import time
from datetime import datetime

DATA_FILE = "students.json"
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


def load_data():

    if not os.path.exists(DATA_FILE):
        # File doesn't exist -> create it with an empty list
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, ValueError):

        print(f"{Colors.RED}Warning: students.json was corrupted. "
              f"Starting with an empty database.{Colors.RESET}")
        return []


def save_data(students):

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)



def generate_student_id(students):

    if not students:
        return "STD001"

    max_num = 0
    for student in students:
        sid = student.get("id", "STD000")
        try:
            num = int(sid.replace("STD", ""))
            max_num = max(max_num, num)
        except ValueError:
            continue

    new_num = max_num + 1
    return f"STD{new_num:03d}"


def is_valid_email(email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None


def is_valid_phone(phone):

    return phone.isdigit() and 7 <= len(phone) <= 15


def calculate_grade(marks):

    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 35:
        return "D"
    else:
        return "F"


def email_exists(students, email, ignore_id=None):

    for student in students:
        if student["email"].lower() == email.lower() and student["id"] != ignore_id:
            return True
    return False


def print_header(title):

    line = "=" * 55
    print(f"\n{Colors.CYAN}{line}")
    print(f"{title.center(55)}")
    print(f"{line}{Colors.RESET}")


def loading_animation(message="Processing"):

    print(f"{Colors.YELLOW}{message}", end="", flush=True)
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print(Colors.RESET)


def pause():

    input(f"\n{Colors.WHITE}Press Enter to continue...{Colors.RESET}")


def get_nonempty_input(prompt):

    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(f"{Colors.RED}This field cannot be empty. Please try again.{Colors.RESET}")



def add_student(students):

    print_header("ADD NEW STUDENT")


    name = get_nonempty_input("Full Name: ")


    while True:
        try:
            age = int(input("Age: ").strip())
            if age <= 0:
                print(f"{Colors.RED}Age must be a positive number.{Colors.RESET}")
                continue
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid whole number for age.{Colors.RESET}")


    gender = get_nonempty_input("Gender: ")


    course = get_nonempty_input("Course: ")


    while True:
        try:
            semester = int(input("Semester: ").strip())
            if semester <= 0:
                print(f"{Colors.RED}Semester must be a positive number.{Colors.RESET}")
                continue
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid whole number for semester.{Colors.RESET}")


    while True:
        phone = input("Phone Number (digits only): ").strip()
        if is_valid_phone(phone):
            break
        print(f"{Colors.RED}Invalid phone number. Use only digits (7-15 digits).{Colors.RESET}")


    while True:
        email = input("Email: ").strip()
        if not is_valid_email(email):
            print(f"{Colors.RED}Invalid email format.{Colors.RESET}")
            continue
        if email_exists(students, email):
            print(f"{Colors.RED}A student with this email already exists.{Colors.RESET}")
            continue
        break

    address = get_nonempty_input("Address: ")

    while True:
        try:
            marks = float(input("Marks (0-100): ").strip())
            if not (0 <= marks <= 100):
                print(f"{Colors.RED}Marks must be between 0 and 100.{Colors.RESET}")
                continue
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number for marks.{Colors.RESET}")


    while True:
        try:
            attendance = float(input("Attendance % (0-100): ").strip())
            if not (0 <= attendance <= 100):
                print(f"{Colors.RED}Attendance must be between 0 and 100.{Colors.RESET}")
                continue
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number for attendance.{Colors.RESET}")


    new_id = generate_student_id(students)
    student = {
        "id": new_id,
        "name": name,
        "age": age,
        "gender": gender,
        "course": course,
        "semester": semester,
        "phone": phone,
        "email": email,
        "address": address,
        "marks": marks,
        "attendance": attendance,
    }

    students.append(student)
    save_data(students)

    loading_animation("Saving student record")
    print_header(f"Student Added Successfully ({new_id})")


def view_students(students):

    print_header("ALL STUDENTS")

    if not students:
        print(f"{Colors.YELLOW}No students found in the database.{Colors.RESET}")
        return

    header = f"{'ID':<8}{'Name':<20}{'Course':<12}{'Sem':<5}{'Marks':<8}{'Attend%':<9}{'Grade':<6}"
    print(f"{Colors.BOLD}{header}{Colors.RESET}")
    print("-" * len(header))

    for s in students:
        grade = calculate_grade(s["marks"])
        row = (f"{s['id']:<8}{s['name']:<20}{s['course']:<12}"
               f"{s['semester']:<5}{s['marks']:<8}{s['attendance']:<9}{grade:<6}")
        print(row)

    print(f"\n{Colors.CYAN}Total Students: {len(students)}{Colors.RESET}")


def display_full_student(student):

    grade = calculate_grade(student["marks"])
    print(f"\n{Colors.GREEN}Student ID   : {student['id']}")
    print(f"Name         : {student['name']}")
    print(f"Age          : {student['age']}")
    print(f"Gender       : {student['gender']}")
    print(f"Course       : {student['course']}")
    print(f"Semester     : {student['semester']}")
    print(f"Phone        : {student['phone']}")
    print(f"Email        : {student['email']}")
    print(f"Address      : {student['address']}")
    print(f"Marks        : {student['marks']}")
    print(f"Attendance   : {student['attendance']}%")
    print(f"Grade        : {grade}{Colors.RESET}")


def search_student(students):

    print_header("SEARCH STUDENT")
    print("Search by:  1. Student ID   2. Name   3. Email")
    choice = input("Enter choice (1-3): ").strip()

    query = input("Enter search text: ").strip().lower()
    results = []

    for s in students:
        if choice == "1" and s["id"].lower() == query:
            results.append(s)
        elif choice == "2" and query in s["name"].lower():
            results.append(s)
        elif choice == "3" and s["email"].lower() == query:
            results.append(s)

    if not results:
        print(f"{Colors.RED}No matching student found.{Colors.RESET}")
        return

    print(f"{Colors.GREEN}Found {len(results)} matching student(s):{Colors.RESET}")
    for s in results:
        display_full_student(s)


def update_student(students):

    print_header("UPDATE STUDENT")
    sid = input("Enter Student ID to update: ").strip().upper()

    student = next((s for s in students if s["id"] == sid), None)
    if not student:
        print(f"{Colors.RED}Student with ID {sid} not found.{Colors.RESET}")
        return

    display_full_student(student)
    print(f"\n{Colors.YELLOW}Press Enter to keep the current value for each field.{Colors.RESET}")


    new_val = input(f"Full Name [{student['name']}]: ").strip()
    if new_val:
        student["name"] = new_val

    while True:
        new_val = input(f"Age [{student['age']}]: ").strip()
        if not new_val:
            break
        try:
            age = int(new_val)
            if age <= 0:
                print(f"{Colors.RED}Age must be positive.{Colors.RESET}")
                continue
            student["age"] = age
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number.{Colors.RESET}")


    new_val = input(f"Gender [{student['gender']}]: ").strip()
    if new_val:
        student["gender"] = new_val

    new_val = input(f"Course [{student['course']}]: ").strip()
    if new_val:
        student["course"] = new_val

    while True:
        new_val = input(f"Semester [{student['semester']}]: ").strip()
        if not new_val:
            break
        try:
            sem = int(new_val)
            if sem <= 0:
                print(f"{Colors.RED}Semester must be positive.{Colors.RESET}")
                continue
            student["semester"] = sem
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number.{Colors.RESET}")

    while True:
        new_val = input(f"Phone [{student['phone']}]: ").strip()
        if not new_val:
            break
        if is_valid_phone(new_val):
            student["phone"] = new_val
            break
        print(f"{Colors.RED}Invalid phone number. Use only digits (7-15 digits).{Colors.RESET}")

    while True:
        new_val = input(f"Email [{student['email']}]: ").strip()
        if not new_val:
            break
        if not is_valid_email(new_val):
            print(f"{Colors.RED}Invalid email format.{Colors.RESET}")
            continue
        if email_exists(students, new_val, ignore_id=student["id"]):
            print(f"{Colors.RED}That email is already used by another student.{Colors.RESET}")
            continue
        student["email"] = new_val
        break

    new_val = input(f"Address [{student['address']}]: ").strip()
    if new_val:
        student["address"] = new_val


    while True:
        new_val = input(f"Marks [{student['marks']}]: ").strip()
        if not new_val:
            break
        try:
            marks = float(new_val)
            if not (0 <= marks <= 100):
                print(f"{Colors.RED}Marks must be between 0 and 100.{Colors.RESET}")
                continue
            student["marks"] = marks
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number.{Colors.RESET}")


    while True:
        new_val = input(f"Attendance [{student['attendance']}]: ").strip()
        if not new_val:
            break
        try:
            att = float(new_val)
            if not (0 <= att <= 100):
                print(f"{Colors.RED}Attendance must be between 0 and 100.{Colors.RESET}")
                continue
            student["attendance"] = att
            break
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number.{Colors.RESET}")

    save_data(students)
    loading_animation("Saving changes")
    print_header("Student Updated Successfully")


def delete_student(students):

    print_header("DELETE STUDENT")
    sid = input("Enter Student ID to delete: ").strip().upper()

    student = next((s for s in students if s["id"] == sid), None)
    if not student:
        print(f"{Colors.RED}Student with ID {sid} not found.{Colors.RESET}")
        return

    display_full_student(student)
    confirm = input(f"\n{Colors.YELLOW}Are you sure you want to delete this student? "
                     f"(yes/no): {Colors.RESET}").strip().lower()

    if confirm == "yes":
        students.remove(student)
        save_data(students)
        loading_animation("Deleting record")
        print_header("Student Deleted Successfully")
    else:
        print(f"{Colors.CYAN}Deletion cancelled.{Colors.RESET}")


def student_report(students):

    print_header("STUDENT REPORT")

    if not students:
        print(f"{Colors.YELLOW}No students found in the database.{Colors.RESET}")
        return

    total = len(students)
    all_marks = [s["marks"] for s in students]
    all_attendance = [s["attendance"] for s in students]

    highest = max(all_marks)
    lowest = min(all_marks)
    avg_marks = sum(all_marks) / total
    avg_attendance = sum(all_attendance) / total

    # Count students per course using a dictionary
    course_counts = {}
    for s in students:
        course_counts[s["course"]] = course_counts.get(s["course"], 0) + 1

    print(f"Total Students        : {total}")
    print(f"Highest Marks         : {highest}")
    print(f"Lowest Marks          : {lowest}")
    print(f"Average Marks         : {avg_marks:.2f}")
    print(f"Average Attendance    : {avg_attendance:.2f}%")
    print(f"\n{Colors.CYAN}Students per Course:{Colors.RESET}")
    for course, count in course_counts.items():
        print(f"  {course:<20}: {count}")


def sort_students(students):

    print_header("SORT STUDENTS")

    if not students:
        print(f"{Colors.YELLOW}No students found in the database.{Colors.RESET}")
        return

    print("Sort by:")
    print("1. Name (A-Z)")
    print("2. Marks (Highest First)")
    print("3. Attendance (Highest First)")
    print("4. Course (A-Z)")
    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        sorted_list = sorted(students, key=lambda s: s["name"].lower())
    elif choice == "2":
        sorted_list = sorted(students, key=lambda s: s["marks"], reverse=True)
    elif choice == "3":
        sorted_list = sorted(students, key=lambda s: s["attendance"], reverse=True)
    elif choice == "4":
        sorted_list = sorted(students, key=lambda s: s["course"].lower())
    else:
        print(f"{Colors.RED}Invalid choice.{Colors.RESET}")
        return

    view_students(sorted_list)


def filter_students(students):

    print_header("FILTER STUDENTS")

    if not students:
        print(f"{Colors.YELLOW}No students found in the database.{Colors.RESET}")
        return

    print("Filter by:")
    print("1. Marks above 90")
    print("2. Marks below 35")
    print("3. Attendance below 75%")
    print("4. By Course")
    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        filtered = [s for s in students if s["marks"] > 90]
    elif choice == "2":
        filtered = [s for s in students if s["marks"] < 35]
    elif choice == "3":
        filtered = [s for s in students if s["attendance"] < 75]
    elif choice == "4":
        course = input("Enter course name: ").strip().lower()
        filtered = [s for s in students if s["course"].lower() == course]
    else:
        print(f"{Colors.RED}Invalid choice.{Colors.RESET}")
        return

    if not filtered:
        print(f"{Colors.YELLOW}No students match this filter.{Colors.RESET}")
        return

    view_students(filtered)


def print_welcome_banner():
    banner = r"""
  
      MANAGEMENT   SYSTEM   (v1.0)
    """
    print(f"{Colors.MAGENTA}{Colors.BOLD}{banner}{Colors.RESET}")
    now = datetime.now().strftime("%A, %d %B %Y  |  %H:%M:%S")
    print(f"{Colors.CYAN}Current Date & Time: {now}{Colors.RESET}")
    loading_animation("Loading Student Management System")


def main_menu():

    print(f"\n{Colors.BLUE}{Colors.BOLD}=========================================")
    print("        STUDENT MANAGEMENT SYSTEM")
    print(f"========================================={Colors.RESET}")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Student Report")
    print("7. Sort Students")
    print("8. Filter Students")
    print("9. Exit")
    print(f"{Colors.BLUE}{'=' * 41}{Colors.RESET}")


def main():

    print_welcome_banner()
    students = load_data()

    while True:
        main_menu()
        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                view_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students)
            elif choice == "6":
                student_report(students)
            elif choice == "7":
                sort_students(students)
            elif choice == "8":
                filter_students(students)
            elif choice == "9":
                confirm = input(f"{Colors.YELLOW}Are you sure you want to exit? "
                                  f"(yes/no): {Colors.RESET}").strip().lower()
                if confirm == "yes":
                    save_data(students)
                    loading_animation("Saving data before exit")
                    print_header("Goodbye! Thank you for using the system.")
                    break
            else:
                print(f"{Colors.RED}Invalid menu option. Please choose 1-9.{Colors.RESET}")
        except Exception as e:
            # Catch-all safety net so the whole program never crashes
            # unexpectedly - always show a friendly error instead.
            print(f"{Colors.RED}An unexpected error occurred: {e}{Colors.RESET}")

        pause()

if __name__ == "__main__":
    main()
