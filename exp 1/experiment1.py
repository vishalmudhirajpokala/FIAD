import csv
import json
import requests

# 1. Create CSV file
data = [
    ["101", "Aarav", 85, 78, 92],
    ["102", "Diya", 90, 88, 95],
    ["103", "Rohan", 67, 72, 70],
    ["104", "Meera", 45, 58, 52],
    ["105", "Kiran", 35, 42, 39]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "name", "python", "dbms", "maths"])
    writer.writerows(data)


# 2. Function to calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


# 3. Read CSV and calculate results
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["python"]),
            int(row["dbms"]),
            int(row["maths"])
        ]

        total = sum(marks)
        average = total / 3

        student = {
            "id": row["id"],
            "name": row["name"],
            "marks": marks,
            "total": total,
            "average": round(average, 2),
            "grade": calculate_grade(average)
        }

        students.append(student)


# 4. Fetch supplementary data from API
try:
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    api_data = response.json()
    source = "Public REST API"

except requests.RequestException:
    api_data = {
        "attendance": {
            "101": 96,
            "102": 91,
            "103": 84,
            "104": 76,
            "105": 68
        }
    }
    source = "Sample JSON"


# 5. Combine student and supplementary data
if "attendance" in api_data:
    attendance = api_data["attendance"]
else:
    attendance = {
        "101": 96,
        "102": 91,
        "103": 84,
        "104": 76,
        "105": 68
    }

for student in students:
    student["attendance"] = attendance.get(
        student["id"], "Not Available"
    )


# 6. Save combined results into JSON
result = {
    "source": source,
    "students": students,
    "api_data": api_data
}

with open("student_results.json", "w") as file:
    json.dump(result, file, indent=4)


# 7. Display output
print("========== STUDENT RESULTS ==========")

for student in students:
    print("\nStudent ID:", student["id"])
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("Total:", student["total"])
    print("Average:", student["average"])
    print("Grade:", student["grade"])
    print("Attendance:", student["attendance"])
    print("-----------------------------------")

print("\nJSON file created successfully!")
print("File Name: student_results.json")
print("Data Source:", source)
