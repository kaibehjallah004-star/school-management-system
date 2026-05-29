
import json
import os

def validate(prompt, is_numeric=False):
    while True:
        value = input(prompt).strip()
        if not value:
            print("Error: Field cannot be empty.")
            continue
        if is_numeric and not value.isdigit():
            print("Error: Must be a number.")
            continue
        return value



subject_assignments = []
students = []
teachers = []
subjects = []
grades = []
enrollments = []
scores = []


# ---------------- FILE HANDLING ---------------- #

def save_data():

    global students, teachers, subjects, grades, enrollments, scores, subject_assignments

    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "school_data.json")

    data = {
        "students": students,
        "teachers": teachers,
        "subjects": subjects,
        "subject_assignments": subject_assignments,
        "grades": grades,
        "enrollments": enrollments,
        "scores": scores
    }
    
    with open(r"C:\Users\diden\Desktop\Group_5_School_Project\school_data.json", "w") as file:
        json.dump(data, file, indent=4)
    print(f"SUCCESS: Data saved correctly to {file_path}")


def load_data():
    global students, teachers, subjects, grades, enrollments, scores, subject_assignments
    file_path = os.path.join(os.path.dirname(__file__), "school_data.json")
    if os.path.exists(file_path):
         with open(file_path, "r") as file:
            data = json.load(file)
            students = data.get("students", [])
            teachers = data.get("teachers", [])
            subjects = data.get("subjects", [])
            grades = data.get("grades", [])
            enrollments = data.get("enrollments", [])
            subject_assignments = data.get("subject_assignments", [])
            scores = data.get("scores", [])
         print("SUCCESS: All records (subjects, students,teachers, grades, scores) loaded!")
    else:
        print("ERROR: File not found at:", file_path)



# ---------------- STUDENT MANAGEMENT ---------------- #

def add_student():
    global students
    student_id = validate("Enter Student ID: ", is_numeric=True)

    if not student_id.isdigit():
        print("ID must be numeric")
        return

    name = validate("Enter Name: ")
    grade  = validate("Enter Grade: ")
    dob = validate("Enter Date of Birth: ")
    gender = validate("Enter Gender (M/F): ")
    phone = validate("Enter Phone Number: ", is_numeric=True)


    student = {
        "id": student_id,
        "name": name,
        "grade": grade,
        "dob":   dob,
        "gender": gender,
        "phone": phone
    }

    students.append(student)
    save_data()
    print("Student added successfully!")

  
def view_all_students():
    global students
    print("DEBUG: You have entered the View Function.")
    load_data()
    print("\n--- Current students Record ---")
    print(f"DEBUG: Number of students found: {len(students)}")
    if not students:
        print("No students found.")
    else:
        
        output = [f"ID: {s.get('id')} | Name: {s.get('name')} | Grade: {s.get('grade')} | DOB: {s.get('dob')} |Gender: {s.get('gender')} | Phone: {s.get('phone')}" for s in students]
           
        print("\n" .join(output))
       
    input("\nPress Enter to return to Student menu...")


def search_student():
    student_id = validate("Enter Student ID to search: ", is_numeric= True)

    for student in students:
        if student["id"] == student_id:
            print(student)
            return

    print("Student not found")



def update_student():
    student_id = validate("Enter Student ID to update: ", is_numeric= True)

    for student in students:
        if student["id"] == student_id:
            student["name"] = validate("Enter new name: ")
            student["grade"] = validate("Enter new grade: ")
            student["gender"] = validate("Enter Gender (M/F): ")
            student["phone"] = validate("Enter Phone Number: ", is_numeric= True)

            save_data()

            print("Student updated successfully")
            return

    print("Student not found")


def delete_student():
    student_id = validate("Enter Student ID to delete: ", is_numeric= True)

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            save_data()

            print("Student deleted successfully")
            return

    print("Student not found")


# ---------------- TEACHER MANAGEMENT ---------------- #

def add_teacher():
    global teachers
    teacher_id = validate("Enter Teacher ID: ", is_numeric= True)
    name = validate("Enter Teacher Name: ")
    qualification = validate("Enter Qualification: ")
    subject = validate("Enter Subject: ")
    phone = validate("Enter Phone: ")

    teacher = {
        "id": teacher_id,
        "name": name,
        "qualification": qualification,
        "subject": subject,
        "phone": phone
    }

    teachers.append(teacher)
    save_data()

    print("Teacher added successfully")

def assign_teacher_to_grade():
    teacher_id = validate("Enter Teacher ID: ", is_numeric= True)
    grade_name = validate("Enter Grade to assign: ")
    for teacher in teachers:
        if teacher["id"] == teacher_id:
            teacher["assigned_grade"] = grade_name
            save_data()
            print(f"Teacher {teacher['name']} assigned to {grade_name}.")
            return
    print("Teacher not found.")


def view_teachers():
    global teachers
    print("DEBUG: I am currently looking at {len(teachers)} teachers. ")
    if not teachers:
        print("No teacher found")
    else:
        print("\n--- Current Teachers Info ---")
        for t in teachers:
            print(f"ID: {t.get('id')} | Name: {t.get('name')} |" 
                  f"Quals: {t.get('qualification')} | Subject: {t.get('subject')} | "
                  f"Phone: {t.get('phone')}")


# ---------------- SUBJECT MANAGEMENT ---------------- #

def add_subject():
    subject = validate("Enter Subject Name: ")

    subjects.append(subject)

    save_data()

    print("Subject added successfully")

def assign_subject_to_grade():
    subject_name = validate("Enter Subject Name: ")
    grade_name = validate("Enter Grade to assign: ")
    print(f"Subject {subject_name} assigned to {grade_name}.")


def view_subjects():
    if not subjects:
        print("No subject found")
        print(f"\n--- Current Subject Records ---")
        for s in subjects:
            print(f"ID: {s.get('id')} | Name: {s.get('name')} | Teacher ID: {s.get('teacher_id', 'Unassigned')}")


# ---------------- GRADE MANAGEMENT ---------------- #

def add_grade():
    grade = validate("Enter Grade Name: ")

    grades.append(grade)

    save_data()

    print("Grade added successfully")

def update_grade():
    grade_name = validate("Enter current Grade name to update: ")
    for grade in grades:
        if grade == grade_name:
            new_name = input("Enter new Grade name: ")
            index = grades.index(grade)
            grades[index] = new_name
            save_data()
            print("Grade updated successfully.")
            return
    print("Grade not found.")

def delete_grade():
    grade_name = validate("Enter Grade name to delete: ")
    if grade_name in grades:
        grades.remove(grade_name)
        save_data()
        print("Grade deleted successfully.")
    else:
        print("Grade not found.")


    def view_grades():
        global grades 
        print("\n--- View All Grades ---")
      
        if not grades:
           print("No grades found.")
        else:
        
            for g in grades:
            
                grade_id = g.get('id', 'N/A')
                grade_name = g.get('name', 'N/A')
                print(f"Grade ID: {g.get('id', 'N/A')} | Name: {g.get('name', 'N/A')}")
            
   
        input("\nPress Enter to return to Grade Menu...")


# ---------------- ENROLLMENT ---------------- #

def enroll_student():
    student_id = validate("Enter Student ID: ", is_numeric= True)
    grade = validate("Enter Grade to enroll in: ")

    for  e in enrollments:
        if e["student_id"] == student_id and e["grade"] == grade:
            print("Student already enrolled in this grade.")
            return

    enrollments.append({"student_id": student_id, "grade": grade})
    save_data()
    print("Student enrolled successfully")



def view_enrollments():
    for enroll in enrollments:
        print(f"Students: {enroll['student_id']} enrolled in Grade: {enroll['grade']}")

# ---------------- SCORES ---------------- #

def add_score():
    student_id = validate("Enter Student ID: ", is_numeric= True)
    subject = validate("Enter Subject: ")

    try:
        score = int(validate("Enter Score: ", is_numeric= True))
    except ValueError:
        print("Score must be a number")
        return

    record = {
        "student_id": student_id,
        "subject": subject,
        "score": score
    }

    scores.append(record)

    save_data()

    print("Score added successfully")


def view_all_scores():
    global scores
    print("\n--- All Student Scores ---")

    if not scores:
        print("No scores found")
    else:
        for sc in scores:
            print(f"Student: {sc['student_id']}, Subject: {sc['subject_id']} | Score: {sc['score']}")
    input("\nPress Enter to return to Score menu---")

# ---------------- REPORTS ---------------- #

    def list_students_by_grade():
     global students
    target_grade = validate("Enter the grade to filter by (e.g., 10): ")
    print(f"\n--- Students in Grade {target_grade} ---")
    found = False
    for s in students:
        if s.get("grade") == target_grade:
            print(f"ID: {s.get('id')} | Name: {s.get('name')}")
            found = True
    if not found:
        print("No students found in that grade.")
    input("\nPress Enter to return...")

    def view_totals():
     global students, teachers, subjects, scores
    print(f"Total Students: {len(students)}")
    print(f"Total Scores: {len(scores)}")
    print(f"Total Teachers: {len(teachers)}")
    print(f"Total Subjects: {len(subjects)}")
    input("\nPress Enter to return...")




# ---------------- MAIN MENU ---------------- #

    def generate_report_card():
     global students, scores
    student_id = validate("Enter Student ID to generate report card: ", is_numeric= True)
    
    
    student = next((s for s in students if s['id'] == student_id), None)
    if not student:
        print("Student not found.")
        return

    print(f"\n--- Report Card: {student['name']} ---")
   
    print("Subject: Math | Score: 85")
    print("Subject: Science | Score: 90")
    print("Subject: English | Score: 88")
    input("\nPress Enter to return...")


def student_menu():
    global students
    found = False 
    while True:
        print("\n--- Student Menu ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Back")
        print("4. Update Student") 
        print("5. Delete Student")
        print("6. Search Student by ID")

        choice = input("Enter choice: ")

        if choice == '1':
            print("\n--- Add New Student ---")
            new_id = validate("Enter Student ID: ", is_numeric= True)
            new_name = validate("Enter Student Name: ")
            new_grade = validate("Enter Student Grade: ")
            new_dob = validate("Enter Date of Birth (DD/MM/YYYY): ")
            gender = validate("Enter Gender (M/F): ")
            phone = validate("Enter Phone: ")


            new_students = {
             'id': new_id,
             'name': new_name,
             'grade': new_grade,
             'dob': new_dob,
             'gender': gender,
             'phone': phone
             
            }
            
            students.append(new_students)
            save_data()
            print("Student added successfully!")

        elif choice == '2':
            print("\n--- Current Student Records ---")
            if not students:
                print("The student list is empty.")
            else:
                for s in students:
                    print(f"ID: {s.get('id')} | Name: {s.get('name')} | Grade: {s.get('grade')} |"
                           f"DOB: {s.get('dob')} | Gender: {s.get('gender')} Phone: {s.get('phone')}")


        elif choice == '3':
            break 

        elif choice == '4':  
            target_id = validate("Enter Student ID to update: ", is_numeric= True)
            found = False
            for s in students:
                if s.get('id') == target_id:
                    s['name'] = validate("Enter new name: ")
                    s['grade'] = validate("Enter new grade: ")
                    s['dob'] = validate("Enter new DOB: ")
                    s['gender'] = validate("Enter gender (M/F): ")
                    s['phone'] = validate("Enter phone: ")

                    print("Student updated successfully!")
                    save_data()
                    found = True
                    break
        

        elif choice == '5': 
             target_id = validate("Enter Student ID to delete: ", is_numeric= True)
             found = False
             for s in students:
              if s.get('id') == target_id:
                    students.remove(s)
                    print("Student deleted successfully!")
                    save_data()
                    found = True
                    break

        
        
        elif choice == '6':
            print("\n--- Search Student by ID ---")
            search_id = validate("Enter Student ID to search: ", is_numeric= True).strip()
            
            found = False        
            for student in students:
                if student.get('id') == search_id:               
                    print(f"Found! Name: {student.get('name')}")
                    found = True
                    break 
            
            
            if not found:
                print("Error: Student not found.")


def teacher_menu():
    while True:
         print("\n--- Teacher Menu ---")
         print("1. Add Teacher")
         print("2. View Teachers Info")
         print("3. Assign Teacher to Grade")
         print("4. Update Teacher Info")
         print("5. Delete Teacher")
         print("6. Assign Subject to Grade")
         print("7. Back")

         choice = input("Enter choice: ") 
         
         if choice == '1':
             print("\n--- Add New Teacher ---")
             t_id = validate("Enter Teacher ID: ", is_numeric= True)
             t_name = validate("Enter Teacher Name: ")
             qual = validate("Enter Qualification: ")
             subj = validate("Enter Subject: ")
             ph = validate("Enter Phone: ")

             new_teacher = {
                 "id": t_id, 
                 "name": t_name,
                 "qualification": qual,
                 "subject": subj,
                 "phone": ph
             }
             teachers.append(new_teacher)
             print("Teacher added successfully!")
             save_data()
        
         elif choice == '2':
             print("\n--- Current Teacher Info ---")
             for t in teachers:
              print(f"ID: {t.get('id')}  |" 
                    f"Name: {t.get('name')} |"
                    f"Qual: {t.get('qualification')} |"
                    f"Subj: {t.get('subject')} |"
                    f"Phone: {t.get('phone')}")

         elif choice == '3': 
              target_id = validate("Enter Teacher ID to assign: ", is_numeric= True)
              grade = validate("Enter Grade to assign (e.g., Tenth Grade): ")
              for t in teachers:
               if t['id'] == target_id:
                    t['grade'] = grade
                    print(f"Teacher assigned to Grade {grade}!")
                    save_data()
                    break

         elif choice == '4': 
                 target_id = validate("Enter Teacher ID to update: ", is_numeric= True)
                 for t in teachers:
                  if t['id'] == target_id:
                    t['name'] = validate("Enter new Name: ")
                    t['qualification'] = validate("Enter new Qualification: ")
                    t['subject'] = validate("Enter new Subject: ")
                    t['phone'] = validate("Enter new Phone: ")
                    print("Teacher info updated!")
                    save_data()
                    break
                 
         elif choice == '5':
                  target_id = validate("Enter Teacher ID to delete: ", is_numeric= True)
                  for t in teachers:
                   if t['id'] == target_id:
                    teachers.remove(t)
                    print("Teacher deleted successfully!")
                    save_data()
                    break
                   
         elif choice == '6': 
                   target_subject = validate("Enter Subject Name: ").strip()
                   target_grade = validate("Enter Grade to assign (e.g., Tenth Grade): ").strip()
                   assignment = {"subject": target_subject, "grade": target_grade}
                   subject_assignments.append(assignment)
                   save_data()
                   print(f"Success! {target_subject} assigned to Grade {target_grade}!.")
                
         elif choice == '7':
                    print("Returning to Main Menu...")
                    break
    else:
        print("Invalid choice, please try again.")
                
                     

def subject_menu():
     while True:
        print("\n--- Subject Menu ---")
        print("1. Add Subject")
        print("2. View Subjects")

        print("3. Back to Main Menu")
        
        choice = input("Enter choice: ")
        
        if choice == '1':

            print("\n--- Add New Subject ---")
            s_name = validate("Enter Subject Name: ")
            s_id = validate("Enter Subject ID: ", is_numeric= True)
            subjects.append({"id": s_id, "name": s_name})
            save_data()
            print(f"Subject '{s_name}' added successfully!")
            
        elif choice == '2':
            print("\n--- Current Subject Records ---")
            if not subjects:
                print("The subject list is empty.")
            else:
                for s in subjects:
                    print(f"ID: {s.get('id', 'N/A')} | Subject: {s.get('name', 'N/A')}")
                    
        elif choice == '3':
         break
            
        else:
            print("Invalid choice, please try again.")



def grade_menu():
    while True:
        print("\n--- Grade Menu ---")
        print("1. Add Grade")
        print("2. View Grades")
        print("4. Update Grade")
        print("5. Delete Grade")
        print("6. Back to Main Menu")
        
        choice = input("Enter choice: ")

        found = False
        
        if choice == '1':
            print("\n--- Add Grade ---")
            g_id = validate("Enter Grade ID: ", is_numeric= True)
            g_name= validate("Enter Grade Name: ")
            new_grade = {"id": g_id, "name": g_name}
            grades.append(new_grade)
            save_data()
            print("Grade assigned successfully!")
            
        elif choice == '2':
            print("\n--- View All Grades ---")
            if not grades:
                print("No grades recorded yet.")
            else:
                for g in grades:
                    g_id = g.get('id', 'N/A')
                    g_name = g.get('name', 'N/A')
                    print(f"Grade ID: {g_id} | Grade Name: {g_name}")

            input("\nPress Enter to return to Grade menu---")
                    
        elif choice == '3':
            break
            

        elif choice == '4': 
            target_id = validate("Enter Grade ID to update: ", is_numeric= True)
            found = False
            for g in grades:
                if g.get('id') == target_id:
                    g['name'] = validate("Enter new Grade Name: ")
                    save_data()
                    print("Grade updated successfully!")
                    found = True
                    break

            if not found:
                print("Grade not found.")

        elif str(choice).strip() == '5':  
             target_id = validate("Enter Grade ID to delete: ", is_numeric= True)
             found = False
             for g in grades:
                 if str(g.get('id')) == str(target_id):
                    grades.remove(g)
                    print("Grade deleted successfully!")
                    save_data()
                    found = True
                    break
             if not found:
                 print("Grade not found.")


        elif choice == '6':
            print("Returning to Main Menu...")
            return
           
        else:
            print("Invalid choice.")

def enrollment_menu():
    while True:
        print("\n--- Enrollment Menu ---")
        print("1. Enroll Student to Grade")
        print("2. View Enrollments")
        print("3. Back to Main Menu")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            s_id = validate("Enter Student ID: ", is_numeric= True)
            g_id = validate("Enter Grade ID: ", is_numeric= True)
            
            new_enroll = {"student_id": s_id, "grade_id": g_id}
            enrollments.append(new_enroll)
            
            save_data()
            print("Student enrolled successfully!")
            
        elif choice == '2':
            if not enrollments:
                print("No enrollments found.")

            else:
                for e in enrollments:
                    print(f"Student: {e.get('student_id')} enrolled in Subject: {e.get('subject_id')}")
        
        elif choice == '3':
            break 

    print("\n--- Enrollment Menu ---")
    pass
                

         
def score_menu():
    global scores, students, teachers  
    while True:
        print("\n--- Score Menu ---")
        print("1. Add a new score")
        print("2. View all scores for every student")
        print("3. View all scores for a specific student")
        print("4. View all scores for a specific teacher")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            student_id = validate("Enter Student ID:", is_numeric= True)
            teacher_id = validate("Enter Teacher ID:", is_numeric= True)
            score_val = validate("Enter Score:", is_numeric= True)

            new_score = {
            "student_id": student_id,
            "teacher_id": teacher_id,
            "score": score_val

        }
            scores.append(new_score)
            save_data()
            print("Score added successfully!")

        elif choice == '2':
            print("\n--- All Student Scores ---")
            for sc in scores:
                    s_id = sc.get('student_id')
                    score_val = sc.get('score')
                    subj_id = sc.get('subject_id')

                    subj_name = next((s.get('name') for s in subjects if s.get('id') == subj_id), "Unknow")
                           

                           
                    print(f"Student ID: {s_id} |Subject: {subj_name} | Score: {score_val}")
            input("\nPress Enter to return...")

        elif choice == '3':
             s_id = validate("Enter Student ID: ", is_numeric= True)
             print(f"\n--- Scores for Student {s_id} ---")
             found = False
             for sc in scores:
                if sc.get('student_id') == s_id:
                    print(f"Subject: {sc.get('subject_id')} | Score: {sc.get('score')}")
                    found = True
             if not found:
                print("No records found for this student.")
             input("\nPress Enter to return...")

        elif choice == '4':
            t_id = validate("Enter Teacher ID: ", is_numeric= True)
            print(f"\n--- Scores for Teacher {t_id} ---")
            found = False
            for sc in scores:
                if sc.get('teacher_id') == t_id:
                    print(f"Student: {sc.get('student_id')} | Subject: {sc.get('subject_id')} | Score: {sc.get('score')}")
                    found = True
            if not found:
                print("No records found for this teacher.")
            input("\nPress Enter to return...")

        elif choice == '5':
            print("Returning to Main Menu...")
        break
    
    else:
     print("Invalid choice.")

        
def reports_menu():
    global students, scores, teachers, subjects
    while True:
        print("\n--- Reports & Summary Menu ---")
        print("1. List of Students by Grade")
        print("2. Generate Student Report Card")
        print("3. View System Summary")
        print("4. Back to Main Menu")
        
        choice = input("Enter choice: ")

        if choice == '1': 
            grade_id = validate("Enter Grade ID: ", is_numeric= True)
            print(f"\n--- Students in Grade {grade_id} ---")
            found = False
            for s in students:
                if s.get('grade') == grade_id:
                    print(f"ID: {s['id']}, Name: {s['name']}")
                    found = True
            if not found:
                print("No students found for this grade.")

        elif choice == '2': 
            s_id = validate("Enter Student ID: ", is_numeric= True)
            print(f"\n--- Report Card for Student {s_id} ---")
            found = False
            for sc in scores:
                if sc.get('student_id') == s_id:
                    sub_id = sc.get('subject_id')

                    subject_name = "Unknown"
                    for sub in subjects:
                        if sub.get('id') == sub_id:
                            subject_name = sub.get('name')
                            break

                    print(f"Subject: {subject_name}  |Score: {sc.get('score')}")
                    found = True

            if not found:
                print("No score recordsfor this student.")
            input("\nPress Enter to return to menu...")




        elif choice == '3': 
            print(f"\n--- System Summary ---")
            print(f"Total Students: {len(students)}")
            print(f"Total Teachers: {len(teachers)}")
            print(f"Total Subjects: {len(subjects)}")
            
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")


        pass
def main_menu():
    while True:
        print("\n--- School Management System ---")
        print("1. Student Menu")
        print("2. Teacher Menu")
        print("3. Subject Menu")
        print("4. Grade Menu")
        print("5. Enrollment Menu")
        print("6. Score Menu")
        print("7. Reports")
        print("8. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            student_menu()
        elif choice == '2':
            teacher_menu()
        elif choice == '3': 
            subject_menu()
        elif choice == '4':
            grade_menu()
        elif choice == '5':
            enrollment_menu()
        elif choice == '6':
            score_menu()
        elif choice == '7':
            reports_menu()
        elif choice == '8':
            print("Exiting system...")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    load_data()
    main_menu()
