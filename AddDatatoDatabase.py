import json

data = {
    "123456": {
        "name": "Mohamed Ramshad",
        "major": "Robotics",
        "Starting_year": 2025,
        "total_attendance": 6,
        "standing": "G",
        "year": 4,
        "last_attendance_time": "2025-03-28 00:54:34"
    },
    "321654": {
        "name": "Mohamed Rashiq",
        "major": "Accountancy",
        "Starting_year": 2024,
        "total_attendance": 5,
        "standing": "G",
        "year": 6,
        "last_attendance_time": "2025-03-28 00:54:34"
    },
    "852741": {
        "name": "Mohamed Rafi",
        "major": "Business",
        "Starting_year": 2003,
        "total_attendance": 20,
        "standing": "A",
        "year": 23,
        "last_attendance_time": "2025-03-28 00:54:34"
    },
    "963852": {
        "name": "Abu Beekaran",
        "major": "Marketing",
        "Starting_year": 2025,
        "total_attendance": 6,
        "standing": "G",
        "year": 4,
        "last_attendance_time": "2025-03-28 00:54:34"
    }
}

with open('studentData.json', 'w') as f:
    json.dump(data, f, indent=4)

print("Student data saved to studentData.json!")