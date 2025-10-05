
import datetime
import struct
from ui_utils import *
from Room import Reservations

roomRecordFormat = 'I50s50sI50s50s20s'
reservationRecordFormat = 'III20s10s10s20s20s20s20s'
recordFormat = "I50s10s20s15s50s20s"


def adminMenu():
    while True:
        clear_screen()
        print_header("👨‍💼 Admin Dashboard")
        
        admin_options = {
            "1": "Manage Bookings",
            "2": "Manage Rooms",
            "3": "Generate Report",
            "4": "Student Accounts",
            "5": "Logout"
        }
        
        print_menu("Admin Services", admin_options)
        choice = get_user_input("Enter your choice (1-5)")

        if choice == '1':
            clear_screen()
            print_header("📋 Booking Management")
            Reservations()
        elif choice == '2':
            clear_screen()
            print_header("🏢 Room Management")
            from Room import rooms
            rooms()
        elif choice == '3':
            clear_screen()
            generateReport()
            pause_screen()
        elif choice == '4':
            clear_screen()
            print_header("👨‍🎓 Student Account Management")
            StudentMenu()
            pause_screen()
        elif choice == '5':
            clear_screen()
            print_info("Logging out from admin portal...")
            print("Thank you for your service! 👋")
            pause_screen()
            break
        else:
            print_error("Invalid choice. Please try again.")
            pause_screen()
    return True


def StudentMenu():
    clear_screen()
    print_header("👨‍🎓 Student Account Management")
    try:
        print("Select an option:")
        print("1. View Students")
        print("2. Edit Student")
        print("3. Delete Student")
        print("4. Add Student")
        print("5. Back to Admin Menu")
        choice = get_user_input("Enter your choice (1-5)")
        if choice == '1':
            getStudents()
        elif choice == '2':
            student_id = get_user_input("Enter Student ID to edit:")
            updateStudentById(student_id)
        elif choice == '3':
            student_id = get_user_input("Enter Student ID to delete:")
            deleteStudentById(student_id)
        elif choice == '4':
             createStudent()
        elif choice == '5':
            return
    except Exception as e:
        print_error(f"Error in Student Menu: {str(e)}")
    pause_screen()


def getStudents():
    clear_screen()
    print_header("👨‍🎓 Student Account Management")
    try:
        with open("users.dat", "rb") as f:
            users = []
            record_size = struct.calcsize(recordFormat)
            header = ["User ID", "Name", "Role", "Student ID", "Phone", "Email", "Registered At"]
            column_widths = [8, 20, 10, 15, 15, 25, 20]
            print_table_header(header, column_widths)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read or len(bytes_read) < record_size:
                    break
                user = struct.unpack(recordFormat, bytes_read)
                role = user[2].decode("utf-8", errors="ignore").strip("\x00").strip()
                if role == "Student":
                    users.append(user)
                    row_data = []
                    for i, field in enumerate(user):
                        if isinstance(field, bytes):
                            decoded_field = field.decode("utf-8", errors="ignore").strip("\x00").strip()
                            row_data.append(decoded_field)
                        else:
                            row_data.append(str(field))
                    print_table_row(row_data, column_widths)
            print_table_footer(column_widths)
            
            if not users:
                print_info("No student accounts found.")
            else:
                print_info(f"Total students: {len(users)}")
                
    except FileNotFoundError:
        print_error("User database file not found.")
    except Exception as e:
        print_error(f"Error reading student data: {str(e)}")
    
    return users
    
    
def updateStudentById(user_id):
    try:
        user_id = int(user_id)
    except ValueError:
        print_error("Invalid User ID format.")
        return False
    current_user = None
    with open("users.dat", "rb") as f:
        record_size = struct.calcsize(recordFormat)
        while True:
            bytes_read = f.read(record_size)
            if not bytes_read or len(bytes_read) < record_size:
                break
            user = struct.unpack(recordFormat, bytes_read)
            if user[0] == user_id:
                current_user = user
                break
    if not current_user:
        print_error(f"User ID {user_id} not found.")
        return False
    print_info(f"Current student data for User ID {user_id}:")
    print(f"Name: {current_user[1].decode('utf-8', errors='ignore').strip('\x00').strip()}")
    print(f"Student ID: {current_user[3].decode('utf-8', errors='ignore').strip('\x00').strip()}")
    print(f"Phone: {current_user[4].decode('utf-8', errors='ignore').strip('\x00').strip()}")
    print(f"Email: {current_user[5].decode('utf-8', errors='ignore').strip('\x00').strip()}")
    print()
    print("Enter new values (press Enter to keep current value):")
    
    new_name = get_user_input("New Name").strip()
    if not new_name:
        new_name = current_user[1].decode('utf-8', errors='ignore').strip('\x00').strip()
    new_student_id = get_user_input("New Student ID").strip()
    if not new_student_id:
        new_student_id = current_user[3].decode('utf-8', errors='ignore').strip('\x00').strip()
    new_phone = get_user_input("New Phone").strip()
    if not new_phone:
        new_phone = current_user[4].decode('utf-8', errors='ignore').strip('\x00').strip()
    
    new_email = get_user_input("New Email").strip()
    if not new_email:
        new_email = current_user[5].decode('utf-8', errors='ignore').strip('\x00').strip()
    
    with open("users.dat", "r+b") as f:
        record_size = struct.calcsize(recordFormat)
        while True:
            pos = f.tell()
            bytes_read = f.read(record_size)
            if not bytes_read or len(bytes_read) < record_size:
                break
            user = struct.unpack(recordFormat, bytes_read)
            if user[0] == user_id:
                updated_record = struct.pack(
                    recordFormat,
                    user_id,
                    new_name.encode('utf-8')[:49] + b'\x00',  # Ensure null-terminated and within limits
                    current_user[2],  # Keep role unchanged
                    new_student_id.encode('utf-8')[:19] + b'\x00',  # Ensure null-terminated and within limits
                    new_phone.encode('utf-8')[:14] + b'\x00',  # Ensure null-terminated and within limits
                    new_email.encode('utf-8')[:49] + b'\x00',  # Ensure null-terminated and within limits
                    current_user[6]  # Keep registered_at unchanged
                )
                f.seek(pos)
                f.write(updated_record)
                print_success(f"User ID {user_id} updated successfully.")
                return True
            
        print_error(f"User ID {user_id} not found.")
        return False

def deleteStudentById(user_id):
    import os
    
    try:
        user_id = int(user_id)
    except ValueError:
        print_error("Invalid User ID format.")
        return False
    
    temp_file = "temp_users.dat"
    found = False
    
    with open("users.dat", "rb") as f, open(temp_file, "wb") as temp_f:
        record_size = struct.calcsize(recordFormat)
        while True:
            bytes_read = f.read(record_size)
            if not bytes_read or len(bytes_read) < record_size:
                break
            user = struct.unpack(recordFormat, bytes_read)
            if user[0] == user_id:
                found = True
                continue  # Skip writing this record to delete it
            temp_f.write(bytes_read)
    
    if found:
        os.replace(temp_file, "users.dat")
        print_success(f"User ID {user_id} deleted successfully.")
    else:
        os.remove(temp_file)
        print_error(f"User ID {user_id} not found.")
    
    return found

def createStudent():
    import os
    
    print_info("Creating new student account:")
    print("Please enter the following information:")
    
    # Collect student data from user input
    name = get_user_input("Student Name").strip()
    if not name:
        print_error("Name is required.")
        return None
    
    student_id = get_user_input("Student ID").strip()
    if not student_id:
        print_error("Student ID is required.")
        return None
    
    phone = get_user_input("Phone Number").strip()
    email = get_user_input("Email Address").strip()
    
    # Generate new user ID
    new_user_id = 1
    try:
        with open("users.dat", "rb") as f:
            record_size = struct.calcsize(recordFormat)
            f.seek(0, os.SEEK_END)
            file_size = f.tell()
            if file_size > 0:
                new_user_id = (file_size // record_size) + 1
    except FileNotFoundError:
        pass  # File doesn't exist yet, start with ID 1
    
    # Create the new record
    with open("users.dat", "ab") as f:
        new_record = struct.pack(
            recordFormat,
            new_user_id,
            name.encode('utf-8')[:49] + b'\x00',  # Ensure null-terminated and within limits
            b'Student\x00',  # Role is always "Student"
            student_id.encode('utf-8')[:19] + b'\x00',  # Ensure null-terminated and within limits
            phone.encode('utf-8')[:14] + b'\x00',  # Ensure null-terminated and within limits
            email.encode('utf-8')[:49] + b'\x00',  # Ensure null-terminated and within limits
            datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S").encode('utf-8')[:19] + b'\x00'
        )
        f.write(new_record)
        print_success(f"New student created with User ID {new_user_id}.")
        return new_user_id




def generateReport():
    clear_screen()
    print_header("📊 Generate Report")
    
    try:
        report_content = generate_system_report()
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Report_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print_success(f"Report generated successfully!")
        print_info(f"Report saved as: {filename}")
        print()
        
        print(report_content)
        
    except Exception as e:
        print_error(f"Error generating report: {str(e)}")


def generate_system_report():
    import datetime
    import struct
    
    current_time = datetime.datetime.now()
    report_content = []
    
    report_content.append("6.แผนการรายงาน")
    report_content.append("")
    report_content.append("1)Generate Report.txt")
    report_content.append("")
    report_content.append("Spark Booking system - Summary Report (Simple)")
    report_content.append("")
    report_content.append(f"Generated At    : {current_time.strftime('%Y-%m-%d %H:%M:%S')} (+07:00)")
    report_content.append("")
    report_content.append("App Version     : 1.0")
    report_content.append("")
    report_content.append("Endianness      : Little-Endian")
    report_content.append("")
    report_content.append("Encoding        : UTF-8 (fixed-length)")
    report_content.append("")
    
    
    columns = [
        ("Request ID", 12),
        ("Room", 16),
        ("Capacity", 10),
        ("Student ID", 16),
        ("Student", 20),
        ("Request Date", 14),
        ("Start", 10),
        ("End", 10),
        ("Status", 12),
        ("Note", 20),
    ]

    def build_divider():
        return "+" + "+".join("-" * width for _, width in columns) + "+"

    def format_row(values, alignments):
        cells = []
        for (value, (_, width), alignment) in zip(values, columns, alignments):
            content_width = width - 2
            text_value = "" if value is None else str(value)
            text_value = text_value.replace("\r", " ").replace("\n", " ")
            if len(text_value) > content_width:
                text_value = text_value[:content_width]
            if alignment == "right":
                formatted = f"{text_value:>{content_width}}"
            elif alignment == "center":
                formatted = f"{text_value:^{content_width}}"
            else:
                formatted = f"{text_value:<{content_width}}"
            cells.append(f" {formatted} ")
        return "|" + "|".join(cells) + "|"


    divider = build_divider()
    header_alignments = ["center"] * len(columns)
    data_alignments = [
        "right",
        "left",
        "right",
        "left",
        "left",
        "left",
        "left",
        "left",
        "left",
        "left",
    ]

    report_content.append(divider)
    report_content.append(format_row([title for title, _ in columns], header_alignments))
    report_content.append(divider)

    reservations_data = get_all_reservations_for_report()
    rooms_data = get_all_rooms_for_report()
    users_data = get_all_users_for_report()

    rooms_dict = {room[0]: room for room in rooms_data}
    users_dict = {user[0]: user for user in users_data}

    for reservation in reservations_data:
        (
            req_id,
            room_id,
            user_id,
            booking_date,
            start_time,
            end_time,
            note,
            created_at,
            updated_at,
            approved,
        ) = reservation

        room_record = rooms_dict.get(room_id)
        room_name = "Unknown"
        capacity = "N/A"
        if room_record:
            room_name = room_record[1].decode("utf-8", errors="ignore").strip("\x00").strip()
            capacity = str(room_record[3])

        user_record = users_dict.get(user_id)
        student_name = "Unknown"
        student_id = str(user_id)
        if user_record:
            student_name = user_record[1].decode("utf-8", errors="ignore").strip("\x00").strip()
            raw_student_id = user_record[3].decode("utf-8", errors="ignore").strip("\x00").strip()
            if raw_student_id:
                student_id = raw_student_id

        booking_date_str = booking_date.decode("utf-8", errors="ignore").strip("\x00").strip()
        if not booking_date_str:
            booking_date_str = "N/A"

        start_time_str = start_time.decode("utf-8", errors="ignore").strip("\x00").strip()
        if not start_time_str:
            start_time_str = "N/A"

        end_time_str = end_time.decode("utf-8", errors="ignore").strip("\x00").strip()
        if not end_time_str:
            end_time_str = "N/A"

        note_str = note.decode("utf-8", errors="ignore").strip("\x00").strip()
        if not note_str:
            note_str = "-"

        status = approved.decode("utf-8", errors="ignore").strip("\x00").strip()
        if not status:
            status = "Unknown"

        row_values = [
            req_id,
            room_name,
            capacity,
            student_id,
            student_name,
            booking_date_str,
            start_time_str,
            end_time_str,
            status,
            note_str,
        ]

        report_content.append(format_row(row_values, data_alignments))

    report_content.append(divider)
    report_content.append("")
    report_content.append("")
    
    total_rooms = len(rooms_data)
    active_rooms = sum(1 for room in rooms_data if b'Available' in room[4])
    maintenance_rooms = sum(1 for room in rooms_data if b'Maintenance' in room[4])
    currently_booking = sum(1 for room in rooms_data if b'InUse' in room[4])
    available_now = sum(1 for room in rooms_data if b'Available' in room[4])
    
    total_users = len(users_data)
    officers = sum(1 for user in users_data if b'Admin' in user[2])
    students = sum(1 for user in users_data if b'Student' in user[2])
    
    total_reservations = len(reservations_data)
    failed_requests = sum(1 for res in reservations_data if b'Rejected' in res[9])
    successful_requests = total_reservations - failed_requests
    
    report_content.append("Summary (ข้อมูลสรุปทั้งหมด)")
    report_content.append("")
    report_content.append(f"    - Total Room        :    {total_rooms}")
    report_content.append(f"    - Active Room       :    {active_rooms}")
    report_content.append(f"    - Maintenance       :    {maintenance_rooms}")
    report_content.append(f"    - Currently Booking :    {currently_booking}")
    report_content.append(f"    - Available Now     :    {available_now}")
    report_content.append("")
    report_content.append("Users (นักเรียนเจ้าหน้าที่)")
    report_content.append("")
    report_content.append(f"    - Total Users       :    {total_users}")
    report_content.append(f"    - Officer           :    {officers}")
    report_content.append(f"    - Student           :    {students}")
    report_content.append("")
    report_content.append("")
    report_content.append("Reservations (คำขอของ)")
    report_content.append("")
    report_content.append(f"    - Total Reservations:    {total_reservations}")
    report_content.append(f"    - Fail Request      :    {failed_requests}")
    report_content.append(f"    - Success           :    {successful_requests}")
    
    return "\n".join(report_content)


def get_all_reservations_for_report():
    import struct
    
    reservations = []
    try:
        with open("reservations.dat", "rb") as f:
            record_size = struct.calcsize(reservationRecordFormat)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read or len(bytes_read) < record_size:
                    break
                reservation = struct.unpack(reservationRecordFormat, bytes_read)
                reservations.append(reservation)
    except FileNotFoundError:
        pass
    return reservations


def get_all_rooms_for_report():
    import struct
    
    rooms = []
    try:
        with open("rooms.dat", "rb") as f:
            record_size = struct.calcsize(roomRecordFormat)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read or len(bytes_read) < record_size:
                    break
                room = struct.unpack(roomRecordFormat, bytes_read)
                rooms.append(room)
    except FileNotFoundError:
        pass
    return rooms


def get_all_users_for_report():
    import struct
    
    users = []
    try:
        with open("users.dat", "rb") as f:
            record_size = struct.calcsize(recordFormat)
            while True:
                bytes_read = f.read(record_size)
                if not bytes_read or len(bytes_read) < record_size:
                    break
                user = struct.unpack(recordFormat, bytes_read)
                users.append(user)
    except FileNotFoundError:
        pass
    return users


if __name__ == "__main__":
    adminMenu()