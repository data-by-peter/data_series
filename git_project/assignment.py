students = ["Alice", "Ben", "Chloe", "David"]
grades = [0 for student in range(len(students))]
index = 0

while index < len(students):
    entry = input(f"Enter {students[index]} grade ('done' to finish, 'stop' to quit entirely): ")

    if entry == "done":
        break                      # normal finish

    elif entry == "stop":
        print("Grade entry cancelled.\n")
        grades = [0 for student in range(len(students))]      # discard everything entered so far
        break                      # stop entering grades completely

    elif entry.isdigit():
        grade = float(entry)
        if grade < 0:
            print("Invalid grade. Negative numbers are not allowed.\n")
            continue            #skip this entry
        else:
            grades[index] = entry
            index += 1
            
print(f"\n   {"Students":<12} {"Grades":<5}")
for index in range(len(students)):
    print(f"{1+index}. {students[index]:<12} {grades[index]:^5}")