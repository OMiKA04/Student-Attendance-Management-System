# Student Attendance Management System

students = {}  # Dictionary to store student data

attendance = {}  # Dictionary to store attendance data


#main menu

def main_menu():
    
    while True:
         
        print("\n                        IIT Campus ")
        print("\n                        Main Menu")
        print("")
        print("")
        print("1) Enroll a new student")
        print("2) View details of a student")
        print("3) View details of all the students according to the branch")
        print("4) Update student details")
        print("5) Mark attendance")
        print("6) View attendance")
        print("7) Exit")
        
        choice = input("Your Choice: ")
        
        if choice == '1':
            enroll_student()
            
        elif choice == '2':
            view_student()
            
        elif choice == '3':
            view_all_students()
            
        elif choice == '4':
            update_student()
            
        elif choice == '5':
            mark_attendance()
            
        elif choice == '6':
            view_attendance()
            
        elif choice == '7':
            print("Exiting... Goodbye!")
            
            break
        
        else:
            print("Invalid choice. Please try again.")

#enroll a new student

            
def enroll_student():
    print("\n                        IIT Campus ")
    print("\n                   Enroll a new student")
    print("")
    print("")
    student_id = input("Student ID - ")
    
    if student_id in students:
        print("Student already exists!")
        return
    if len(student_id)>=9:
        print("Invalid Student ID. Must be 9 digits.")
        return

    nic = input("NIC- ")
    if len(nic)> 10:
        print("Invalid NIC. Must be 10 characters.")
        return

    first_name = input("First Name - ")
    if len(first_name) > 10:
        print("First Name too long. Must be within 10 characters.")
        return
    
    last_name = input("Last Name - ")
    if len(last_name) > 15:
        print("Last Name too long. Must be within 15 characters.")
        return
   
    birth_date = input("Birth Date (DD-MM-YYYY) - ")

    address = input("Permanent Address - ")
    if len(address) > 15:
        print("Address too long. Must be within 15 characters.")
        return
    
    phone_number = input("Phone Number (10 digits) - ")
    if len(phone_number) > 10:
        print("Invalid Phone Number. Must be 10 digits.")
        return

    tutorial_group = input("Tutorial Group - ")
    
    centre = input("Centre -")
    print("")
    print("")

    save = input("Do you want to save the details (Yes/No)? ").strip().lower()


    if save =="yes":
        students[student_id] = {
            "NIC": nic,
            "First Name": first_name,
            "Last Name": last_name,
            "Birth Date": birth_date,
            "Address": address,
            "Phone Number": phone_number,
            "Tutorial Group": tutorial_group,
            "Centre": centre
             }
        print("Student enrolled successfully!")
    elif save =="no":
            print("Student details are not saved!")
    else:
            print("invalid choice!")


#View details of a student

            
def view_student():
    print("\n                        IIT Campus ")
    print("\n               View details of a student")
    
    student_id = input("Enter Student ID to view details: ")
    if student_id in students:
        print("\nStudent Details:")
        for key, value in students[student_id].items():
            print(f"{key}- {value}")
    else:
        print("Student not found!")
    print("")
    print("")
    another_student=input("Do you want to view another student's details(Yes/No)? ").strip().lower()
    if another_student== "yes":
        view_student()
    elif another_student=="no":
        return


#View details of all students

        
def view_all_students():
    print("\n                        IIT Campus ")
    print("\n           View details of all the students")
    
    if not students:
        print("No students enrolled yet.")
        return

    print("\nDetails of All Students:")
    print("Student ID | First Name | Last Name | Tutorial Group | Centre")
    for student_id, details in students.items():
        print(f"{student_id}  |  {details['First Name']}  |   {details['Last Name']}   |   {details['Tutorial Group']}   |   {details['Centre']}")
    print("")
    print("")
    update=input("Do you want to update the details (Yes/No)? ").strip().lower()
    if update=="yes":
        update_student()
    elif update=="no":
        return
    else:
        print("Invalid choice!")

        
#update student details

        
def update_student():
    print("\n                        IIT Campus ")
    print("\n                   Update student details")
    
    
    student_id = input("Enter Student ID to update details: ")
    
    if student_id in students:
        print("Enter new details (leave blank to keep current value):")
        details = students[student_id]
        details['NIC'] = input(f"NIC ({details['NIC']}): ") or details['NIC']
        details['First Name'] = input(f"First Name ({details['First Name']}): ") or details['First Name']
        details['Last Name'] = input(f"Last Name ({details['Last Name']}): ") or details['Last Name']
        details['Birth Date'] = input(f"Birth Date ({details['Birth Date']}): ") or details['Birth Date']
        details['Address'] = input(f"Address ({details['Address']}): ") or details['Address']
        details['Phone Number'] = input(f"Phone Number ({details['Phone Number']}): ") or details['Phone Number']
        details['Tutorial Group'] = input(f"Tutorial Group ({details['Tutorial Group']}): ") or details['Tutorial Group']
        details['Centre'] = input(f"Centre ({details['Centre']}): ") or details['Centre']
        print("Student details updated successfully!")
        
    else:
        print("Student not found!")

        
#mark attendance

        
def mark_attendance():
    print("\n                        IIT Campus ")
    print("\n                    Mark Attendance")
    
    centre = input("Enter Centre: ")
    
    tutorial_group = input("Enter Tutorial Group: ")
    
    date = input("Enter Date (DD-MM-YYYY): ")
    
    save1=input("Do you want to save the details (Yes/No)?").strip().lower()

    if save1 =="yes":
          attendance[(centre, tutorial_group, date)] = {}
    for student_id, details in students.items():
        if details['Tutorial Group'] == tutorial_group and details['Centre'] == centre:
            status = input(f"Is Student {student_id} (Present/Absent): ")
            attendance[(centre, tutorial_group, date)][student_id] = status
    if save1 =="no":
            print("Details are not saved!")
 
    print("Attendance marked successfully!")

    
#View attendance

    
def view_attendance():
    print("\n                        IIT Campus ")
    print("\n                     View Attendance")
    
    student_id = input("Student ID: ")
    start_date = input("From (DD-MM-YYYY): ")
    end_date = input("To (DD-MM-YYYY): ")

    print("\nAttendance Details:")
    for (centre, tutorial_group, date), records in attendance.items():
        if start_date <= date <= end_date and student_id in records:
            print(f"Date: {date}, Status: {records[student_id]}")
    print("Attendance records displayed.")
    print("")
    direct=input("Do you want to direct to the main menu (Yes/No)? ").strip().lower()
    if direct=="yes":
        return
    elif direct=="no":
        view_attendance()
    else:
        print("Invalid choice!")
    
    
   
# Run the program

if __name__ == "__main__":
    main_menu()
