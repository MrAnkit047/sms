marks1 = int(input("English: "))
marks2 = int(input("Maths: "))
marks3 = int(input("Science: "))
marks4 = int(input("Social Studies: "))
sum = marks1 + marks2 + marks3 + marks4
print("Total Marks: " + str(sum))
percentage = (sum / 400) * 100
print ("Percentage: " + str(percentage) + "%")
if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 70:
    print("Grade: C")
elif percentage >= 60:
    print("Grade: D")
else: 
    print("Grade: F")