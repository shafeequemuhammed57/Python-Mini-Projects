#Create a program that accepts marks of five subjects and calculates Total Avarage, Grade, and Pass/Fail

#Input - English, Maths, Science, Social, Computer


def get_marks():
#mark input

    English = int(input("Enter mark for English:"))
    Maths = int(input("Enter mark for Maths:"))
    Science = int(input("Enter your mark for Science:"))
    Social = int(input("Enter your mark for Social:"))
    Computer = int(input("Enter your mark for Computer:"))
    return English , Maths, Science, Social, Computer
#Calculations
def calculate_total(English, Maths, Social, Science):
    total = English + Maths + Science + Social + Computer
    return total
def calculate_avarage(total):
    average = total/5
    return average

#Conditions

def display_result(Grade):
    if Grade == "F" :
        result = "Fail"
    else:
        result = "Pass" 
    print("Result is", result)
#grade rules
def find_grade(average):
    
    if average >= 90 :
        grade = "A+"
    elif average >= 80 and average <= 89 :
        grade = "A"
    elif average >= 70 and average <= 79 :
            grade = "B"
    elif average >= 60 and average <= 69 :
            grade = "C"
    elif average >= 50 and average <= 59 :
            grade = "D"
    else:
         grade = "F"
    print("Average:", Avarage)

English, Maths, Science, Social, Computer = get_marks()

Total_Marks = calculate_total(English, Maths, Social, Science)
Avarage = calculate_avarage(Total_Marks)
Grade = find_grade(Avarage)
Result = display_result(Grade)