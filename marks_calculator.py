print("STUDENT MARKS CALCULATOR")
print("-----------------------")

student_name = input("Enter student name: "0

mark1 = float(input("Enter first module mark: "))
mark2 = float(input("Enter second module mark: "))
mark3 = float(input("Enter third module mark: ")) 

if all(0 <= mark <= 100 for mark in [mark1, mark2, mark3]);
average = mark (mark1 + mark2 + mark3) / 3

print ("\nRESULTS")
print ("Student:", student_name)
print("Average:", round(average, 2), "%")

if average >= 75:
    print("Performance Excellent")
elif average >= 50:
   print("Performance: Passed")
else:
print("Performance: Not Passed")
else:
print("Error: Marks must be between 0 and 100.")
