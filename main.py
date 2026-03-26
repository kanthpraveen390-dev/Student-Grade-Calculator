
print("----- Student Grade Calculator -----")
tamil = float(input("Enter Tamil mark: "))
english = float(input("Enter English mark: "))
maths = float(input("Enter Maths mark: "))
science = float(input("Enter Science mark: "))
social = float(input("Enter Social mark: "))
total = tamil + english + maths + science + social
average = total / 5
print("Total Marks =", total)
print("Average Marks =", average)
if average >= 90:
grade = "A"
elif average >= 75:
grade = "B"
elif average >= 60:
grade = "C"
elif average >= 50:
grade = "D"
else:
grade = "Fail"
