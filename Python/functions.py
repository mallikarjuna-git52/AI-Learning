def calculate_average(*args):
    if not args:
        return 0
    return sum(args) / len(args)

def student_report(name, *marks, course="Python", **details):
    avg = calculate_average(*marks)
    
    print(f"Student Name: {name}")
    print(f"Course: {course}")
    
    for key, value in details.items():
        print(f"{key.capitalize()}: {value}")
        
    print(f"Marks: {marks}")
    print(f"Average Marks: {avg}")

student_report(
    "Mallikarjuna", 
    85, 90, 95, 80, 
    course="Artificial Intelligence", 
    age=25, 
    location="Hyderabad"
)

