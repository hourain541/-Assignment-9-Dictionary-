#Question 1 — Student Profile System
student = {
    "name": "hourain",
    "age": 18,
    "city": "karachi",
    "hobbies": ["badminton", "playing games", "using mobile phones"],
    "skills": ["teaching", "python & javascript", "web developer"]
}

print(student["name"])
print(student["hobbies"][0])
print(len(student["skills"]))

#Question 2 — Student Marks System
marks = {
    "student1": {
        "maths": 75,
        "english": 70,
        "science": 50,
        "computer": 60,
    }
}

total_marks = marks["student1"]["maths"] + marks["student1"]["english"] + marks["student1"]["science"] + marks["student1"]["computer"]
print("total marks:", total_marks)
average_marks = total_marks / 4
print("Average Marks:", average_marks)

#Question 3 — Grade Checking System
average_marks = 75
if average_marks >=80:
    grade = "A"
    status = "passed"
elif average_marks >= 70:
    grade = "B"
    status = "passed"
elif average_marks >= 60:
    grade = "C"
    status = "passed"
else:
    grade = "fail"
    status = "failed"

print(f"final Grade: {grade}")
print(f"status: {status}")

#Question 4 — Attendance Management System
attendance = {
    "student_1":{
        "total_classes":40,
        "attendance_classes": 28
    }
}
total = attendance["student_1"]["total_classes"]
attendance = attendance["student_1"]["attendance_classes"]
attendance_percentage = (attendance / total)* 100
print(f"Attendence percentage:{attendance_percentage:.2f}%")
if attendance_percentage < 75:
    print("short Attendance")
else:
    print("Eligible For Exam")


    #Question 5 — Fee Management System
student = {
    "name": "Ali",
    "roll_no": 101,
    "fees_paid": True
}
if student["fees_paid"]:
    print("Fees Cleared")
else:
    print("Fees Pending")


 # Question 6 — Skills Management System
student = {
     "skills": ["javascript", "teaching","sketching"]
 }
student["skills"].append("python")
student["skills"].remove("teaching")
print("updated skills:",student["skills"])
print("total skills:", len(student["skills"]))

# Question7-Login Authentication System
user = {
    "username": "admin",
    "password": "1234"
}

u = input("Enter username: ")
p = input("Enter password: ")

if u == user["username"] and p == user["password"]:
    print("Login Successful")
else:
    print("Invalid Credentials")

#Question 8 — Address Management System
address = {
    "student_1": {
        "area": "Downtown",
        "street": "Main Street",
        "house_number": "123-B"
    }
}

current = address["student_1"]
print(f"Complete Address: House {current['house_number']}, {current['street']}, {current['area']}")
address["student_1"]["area"] = "Uptown"
address["student_1"]["zip_code"] = "75500"
print("Updated Profile:", address["student_1"])

#Question 9 — Multiple Students Database
students = {
    "student1": {
        "name": "Ali",
        "city": "Karachi",
        "marks": 85
    },
    "student2": {
        "name": "Sara",
        "city": "Lahore",
        "marks": 92
    }
}

print("Student 1 Name:", students["student1"]["name"])
print("Student 2 Marks:", students["student2"]["marks"])
students["student1"]["city"] = "Islamabad"
print("Updated Student 1 City:", students["student1"]["city"])


#Question 10 — Final Student Report Card System

print("--- Enter Student Details ---")
name = input("Enter Student Name: ")
city = input("Enter City: ")
house_num = input("Enter House Number: ")
street = input("Enter Street: ")
area = input("Enter Area: ")
marks_input = input("Enter marks obtained in 3 subjects (separated by spaces, e.g., 85 90 78): ")
marks_list = list(map(int, marks_input.split()))
total_classes = int(input("Enter total number of classes held: "))
attended_classes = int(input("Enter number of classes attended: "))
skills_input = input("Enter student skills (separated by commas, e.g., Python, HTML): ")
skills_list = [skill.strip() for skill in skills_input.split(",")]
fee_input = input("Is the fee paid? (yes/no): ").strip().lower()
fee_status = "Fee Cleared" if fee_input == "yes" else "Pending"
total_obtained = sum(marks_list)
total_possible_marks = len(marks_list) * 100
average_percentage = (total_obtained / total_possible_marks) * 100

if average_percentage >= 90:
    grade = "A+"
elif average_percentage >= 80:
    grade = "A"
elif average_percentage >= 70:
    grade = "B"
elif average_percentage >= 60:
    grade = "C"
else:
    grade = "Fail"

attendance_percentage = (attended_classes / total_classes) * 100
report_card = {
    "student_1": {
        "profile": {
            "name": name, 
            "city": city
        },
        "address": {
            "house_number": house_num, 
            "street": street, 
            "area": area
        },
        "marks": marks_list,
        "total": total_obtained,
        "average": round(average_percentage, 2),
        "grade": grade,
        "attendance": {
            "total_classes": total_classes,
            "attended_classes": attended_classes,
            "percentage": round(attendance_percentage, 2)
        },
        "fee_status": fee_status,
        "skills": skills_list
    }
}

student = report_card["student_1"]
print("\n" + "="*40)
print(f"{'STUDENT FINAL REPORT CARD':^40}")
print("="*40)
print(f"Name:        {student['profile']['name']}")
print(f"City:        {student['profile']['city']}")
print(f"Address:     {student['address']['house_number']}, {student['address']['street']}, {student['address']['area']}")
print("-" * 40)
print(f"Marks List:  {student['marks']}")
print(f"Total Marks: {student['total']} / {total_possible_marks}")
print(f"Average %:   {student['average']}%")
print(f"Grade:       {student['grade']}")
print("-" * 40)
print(f"Attendance:  {student['attendance']['attended_classes']}/{student['attendance']['total_classes']} ({student['attendance']['percentage']}%)")
print(f"Fee Status:  {student['fee_status']}")
print(f"Skills:      {', '.join(student['skills'])}")
print("="*40)