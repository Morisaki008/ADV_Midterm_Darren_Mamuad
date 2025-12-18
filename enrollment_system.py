print("=== STUDENT ENROLLMENT SYSTEM ===")

name = input("Full Name: ")
address = input("Address: ")
age = int(input("Age: "))

courses = ["BSIT", "BSCS", "BSIS"]
print("\nAvailable Courses:")
for i, c in enumerate(courses, 1):
    print(f"{i}. {c}")

course_choice = int(input("Select course (1-3): "))
course = courses[course_choice - 1]

subjects = ["Math", "Programming", "Networking", "Database"]
print("\nAvailable Subjects:")
for i, s in enumerate(subjects, 1):
    print(f"{i}. {s}")

selected = input("Enter subject numbers (comma-separated): ")
selected_list = selected.split(",")

rate = 1500
total = len(selected_list) * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", course)
print("Subjects Enrolled:")
for i in selected_list:
    print("-", subjects[int(i)-1])
print("Total Payment: PHP", total)
print("Thank You for Enrolling !")
