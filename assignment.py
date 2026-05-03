students = []

def displayMenu():
    print("\n" + "=" * 40)
    print("     STUDENT RECORD MANAGER")
    print("=" * 40)
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Show Statistics")
    print("5. Save to File")
    print("6. Load from File")
    print("7. Exit")
    print("-" * 40)

def addStudent():
    print("\n--- Add New Student ---")
    
    # FIRST: Ask for input and STORE in variables
    student_id = input("Enter Student ID (e.g., S101): ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks (0-100): "))
    # SECOND: Use those variables to create the dictionary
    student = {
        'id': student_id,
        'name': name,
        'age': age,
        'marks': marks
    }
    
    # THIRD: Add to list and print confirmation
    students.append(student)
    print(f"\n✓ Student {name} (ID: {student_id}) added successfully!")

def displayStudents():
    if len(students) == 0:
        print("\nNo student records found.")
        return
    
    print("\n" + "=" * 70)
    print(f"{'ID':<10} {'Name':<20} {'Age':<6} {'Marks':<8}")
    print("=" * 70)
    
    for student in students:
        print(f"{student['id']:<10} {student['name']:<20} {student['age']:<6} {student['marks']:<8.2f}")
    
    print("=" * 70)
    print(f"Total students: {len(students)}")

def searchStudent():
    if len(students) == 0:
        print("\nNo student records found.")
        return
    
    search_id = input("\nEnter Student ID to search: ")
    
    for student in students:
        if student['id'] == search_id:
            print("\n" + "-" * 40)
            print("STUDENT FOUND")
            print("-" * 40)
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Marks: {student['marks']}")
            print("-" * 40)
            return
    
    print(f"\nStudent with ID '{search_id}' not found.")

def calculateStatistics():
    if len(students) == 0:
        print("\nNo student records found.")
        return
    
    total_students = len(students)
    total_marks = 0
    highest = students[0]['marks']
    lowest = students[0]['marks']
    
    for student in students:
        marks = student['marks']
        total_marks += marks
        if marks > highest:
            highest = marks
        if marks < lowest:
            lowest = marks
    
    average = total_marks / total_students
    
    print("\n" + "=" * 50)
    print("STATISTICS")
    print("=" * 50)
    print(f"Number of students: {total_students}")
    print(f"Highest marks: {highest}")
    print(f"Lowest marks: {lowest}")
    print(f"Average marks: {average:.2f}")
    print("=" * 50)

def saveToFile():
    if len(students) == 0:
        print("\nNo records to save.")
        return
    
    filename = input("Enter filename to save: ")
    
    try:
        file = open(filename, 'w')
        for student in students:
            file.write(f"{student['id']},{student['name']},{student['age']},{student['marks']}\n")
        file.close()
        print(f"Saved {len(students)} records to {filename}")
    except:
        print("Error saving to file")

def loadFromFile():
    global students
    
    filename = input("Enter filename to load: ")
    
    try:
        file = open(filename, 'r')
        students = []
        for line in file:
            parts = line.strip().split(',')
            if len(parts) == 4:
                student = {
                    'id': parts[0],
                    'name': parts[1],
                    'age': int(parts[2]),
                    'marks': float(parts[3])
                }
                students.append(student)
        file.close()
        print(f"Loaded {len(students)} records from {filename}")
    except:
        print("Error loading from file")

def main():
    while True:
        displayMenu()
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == '1':
            addStudent()
        elif choice == '2':
            displayStudents()
        elif choice == '3':
            searchStudent()
        elif choice == '4':
            calculateStatistics()
        elif choice == '5':
            saveToFile()
        elif choice == '6':
            loadFromFile()
        elif choice == '7':
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-7.")

# Start the program
main()