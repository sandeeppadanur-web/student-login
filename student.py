name = input("Enter student name: ")
usn = input("Enter USN: ")

m1 = float(input("Enter subject 1 marks: "))
m2 = float(input("Enter subject 2 marks: "))
m3 = float(input("Enter subject 3 marks: "))

average = (m1 + m2 + m3) / 3

print("\nStudent Details")
print("Name:", name)
print("USN:", usn)
print("Average Marks:", average)