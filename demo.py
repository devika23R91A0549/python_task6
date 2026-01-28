# collections_demo.py

# 1. Store student names in a list
students = ["Sai", "Anil", "Ravi", "Sai", "Kiran"]
print("Original student list:", students)

# 2. Add elements to list
students.append("Meena")
print("\nAfter adding a student:", students)

# 3. Remove elements from list
students.remove("Ravi")
print("After removing a student:", students)

# 4. Sort the list
students.sort()
print("After sorting:", students)

# 5. Use tuple for fixed data (immutable)
college_info = ("ABC College", "Hyderabad", 2026)
print("\nCollege Info (Tuple):", college_info)

# 6. Convert list to set to remove duplicates
student_set = set(students)
print("\nUnique students (Set):", student_set)

# 7. Perform set operations
new_students = {"Kiran", "Vamsi", "Arjun"}

print("\nSet Operations:")
print("Union:", student_set | new_students)
print("Intersection:", student_set & new_students)
print("Difference:", student_set - new_students)

# 8. Iterate over collections
print("\nIterating over list:")
for student in students:
    print(student)

print("\nIterating over set:")
for student in student_set:
    print(student)

print("\nIterating over tuple:")
for info in college_info:
    print(info)

# 9. Compare mutable vs immutable
print("\nMutable vs Immutable:")
print("List is mutable (can change elements)")
students[0] = "Suresh"
print("Updated list:", students)

print("Tuple is immutable (cannot change elements)")
print("Tuple remains same:", college_info)

# 10. Print formatted output
print("\nFormatted Output:")
print(f"Total Students: {len(student_set)}")
print(f"College Name: {college_info[0]}")
print(f"Graduation Year: {college_info[2]}")
