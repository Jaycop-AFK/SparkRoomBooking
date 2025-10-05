from Student import studentMenu
from admin_imprements import adminMenu
from ui_utils import *

import datetime
import struct


recordFormat = "I50s10s20s15s50s20s"


def main():
    while True:
        print_welcome()
        main_options = {
            "1": "Student Portal",
            "2": "Admin Portal", 
            "3": "Exit System"
        }
        print_menu("Main Menu", main_options)
        choice = get_user_input("Enter your choice (1-3)")
        if choice == '1':
            while True:
                clear_screen()
                print_header("🎓 Student Portal")
                
                student_options = {
                    "1": "Login with Student ID",
                    "2": "Register as New Student",
                    "3": "Back to Main Menu"
                }
                print_menu("Student Access", student_options)
                sub_choice = get_user_input("Enter your choice (1-3)")
                
                if sub_choice == '1':
                    clear_screen()
                    print_header("🔐 Student Login")
                    login_student()
                elif sub_choice == '2':
                    clear_screen()
                    print_header("📝 Student Registration")
                    register_student()
                elif sub_choice == '3':
                    break
                else:
                    print_error("Invalid choice. Please try again.")
                    pause_screen()
        elif choice == '2':
            while True:
                clear_screen()
                print_header("👨‍💼 Admin Portal")
                
                admin_options = {
                    "1": "Login with Admin Email",
                    "2": "Register as New Admin",
                    "3": "Back to Main Menu"
                }
                print_menu("Admin Access", admin_options)
                sub_choice = get_user_input("Enter your choice (1-3)")
                if sub_choice == '1':
                    clear_screen()
                    print_header("🔐 Admin Login")
                    login_admin()
                elif sub_choice == '2':
                    clear_screen()
                    print_header("📝 Admin Registration")
                    admin_register()
                elif sub_choice == '3':
                    break
                else:
                    print_error("Invalid choice. Please try again.")
                    pause_screen()
        elif choice == '3':
            clear_screen()
            print_info("Thank you for using SparkRoom Booking System!")
            print("\nGoodbye! 👋")
            break
        else:
            print_error("Invalid choice. Please try again.")
            pause_screen()


def register_student():
    print_info("Please fill in your information")
    
    with open("users.dat", "ab") as f:
        userId = f.tell() // struct.calcsize(recordFormat) + 1
        Name = get_user_input("Enter your full name").encode('utf-8')
        Role = "Student".encode('utf-8')
        StdId = get_user_input("Enter your student ID").encode('utf-8')
        Phone = get_user_input("Enter your phone number").encode('utf-8')
        Email = get_user_input("Enter your email address").encode('utf-8')
        createdAt = get_current_datetime_readable().encode('utf-8')
        data = struct.pack(recordFormat, userId, Name, Role, StdId, Phone, Email, createdAt)
        f.write(data)
    
    print_success("Student registered successfully! 🎉")
    pause_screen()
    
    
def admin_register():
    print_info("Please fill in your administrator information")
    
    with open("users.dat", "ab") as f:
        userId = f.tell() // struct.calcsize(recordFormat) + 1
        Name = get_user_input("Enter your full name").encode('utf-8')
        Role = "Admin".encode('utf-8')
        StdId = "N/A".encode('utf-8')  # Admin doesn't have student ID
        Phone = get_user_input("Enter your phone number").encode('utf-8')
        Email = get_user_input("Enter your email address").encode('utf-8')
        createdAt = get_current_datetime_readable().encode('utf-8')
        data = struct.pack(recordFormat, userId, Name, Role, StdId, Phone, Email, createdAt)
        f.write(data)
    
    print_success("Admin registered successfully! 🎉")
    pause_screen()
    
    
def login_admin():
    continue_login = True

    while continue_login:
        input_email = get_user_input("Enter your admin email").encode('utf-8')
        
        with open("users.dat", "rb") as f:
            record_size = struct.calcsize(recordFormat)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read:
                    break
                userId, name, role, stdId, phone, email, createdAt = struct.unpack(recordFormat, bytes_read)
                if email.rstrip(b'\x00') == input_email:
                    admin_name = name.decode('utf-8').rstrip()
                    print_success(f"Welcome back, {admin_name}! 👋")
                    pause_screen()
                    adminMenu()
                    return True
        
        print_error("Admin email not found.")
        retry = get_user_input("Do you want to try again? (y/n)")
        if retry.lower() != 'y':
            continue_login = False
        
    return False


def login_student():
    continue_login = True

    while continue_login:
        std_id = get_user_input("Enter your student ID").encode('utf-8')
        
        with open("users.dat", "rb") as f:
            record_size = struct.calcsize(recordFormat)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read:
                    break
                userId, name, role, stored_stdId, phone, email, createdAt = struct.unpack(recordFormat, bytes_read)
                if stored_stdId.rstrip(b'\x00') == std_id:
                    student_name = name.decode('utf-8').rstrip()
                    print_success(f"Welcome back, {student_name}! 👋")
                    pause_screen()
                    studentMenu(userId)  # ส่ง userId ไปด้วย
                    return True
        
        print_error("Student ID not found. Please register first.")
        retry = get_user_input("Do you want to try again? (y/n)")
        if retry.lower() != 'y':
            continue_login = False
        
    return False    
    


if __name__ == "__main__":
    main()