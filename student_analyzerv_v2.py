def grades(marks):
   if marks >= 90:
       return "A"
   elif marks >= 80:
       return "B"
   elif marks >= 70:
       return "C"
   elif marks >= 60:
       return "D"
   elif marks < 60:
       return "F"

def studentAnalyzer():
    students = []
    marks = []

    while True:
        student_inp = input("Enter the name of the student:-  ")
        marks_inp = input("Enter the marks:- ")

        if student_inp.lower() == "done":
            break
        try:
            float_marks_inp = float(marks_inp)
            if float_marks_inp < 0:
                print("Marks cannot be negative. ")
                continue
            students.append(student_inp)
            marks.append(float_marks_inp)
        except:
            print("Error Occured.")
            continue

    if len(students) == 0:
        print("No student's marks entered")
        return

    total_students = len(students)
    total_marks = sum(marks)
    average = total_marks/total_students
    topper = marks.index(max(marks))
    lowest = marks.index(min(marks))
    gradeA = 0
    gradeB = 0
    gradeC = 0
    gradeD = 0
    gradeF = 0

    print("---Class Report----")
    print("Total Students: ", total_students)
    i = 0
    while i < len(students):
        grade = grades(marks[i])
        print(students[i] + ":" + str(int(marks[i])) + "(" + grade + ")")
        if grade == "A":
            gradeA += 1
        elif grade == "B":
            gradeB += 1
        elif grade == "C":
            gradeC += 1
        elif grade == "D":
            gradeD += 1
        elif grade == "F":
            gradeF += 1
        i += 1
    
    print("Class Average:- ", average)
    print("Topper:- ", students[topper] + "(" + str(int(marks[topper])) + ")")
    print("Lowest:- ", students[lowest] + "(" + str(int(marks[lowest])) + ")")

    print("Grade Distribution:-  \n" )
    print("A", gradeA) 
    print("B", gradeB)
    print("C", gradeC)
    print("D", gradeD)
    print("F", gradeF)
    

    
studentAnalyzer()

    

        


            