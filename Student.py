import struct
from ui_utils import *
from Room import getOwnRequest, viewAvailableRooms, bookingRequest


def studentMenu(current_user_id):
    while True:
        clear_screen()
        print_header("🎓 Student Dashboard")
        
        student_options = {
            "1": "View Available Rooms",
            "2": "Make Room Reservation",
            "3": "View My Bookings",
            "4": "Logout"
        }
        print_menu("Student Services", student_options)
        choice = get_user_input("Enter your choice (1-4)")
        
        if choice == '4':
            clear_screen()
            print_info("Logging out from student portal...")
            print("See you soon! 👋")
            pause_screen()
            break
        elif choice == '1':
            clear_screen()
            print_header("🏢 Available Rooms")
            viewAvailableRooms()
            pause_screen()
        elif choice == '2':
            clear_screen()
            print_header("📅 Make Reservation")
            bookingRequest(current_user_id)
            pause_screen()
        elif choice == '3':
            clear_screen()
            print_header("📋 My Bookings")
            getOwnRequest(current_user_id)
            pause_screen()
        else:
            print_error("Invalid choice. Please try again.")
            pause_screen()
    
    return True



if __name__ == "__main__":
    studentMenu()