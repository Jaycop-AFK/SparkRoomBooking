import struct
import datetime
from ui_utils import *


roomRecordFormat = 'I50s50sI50s50s20s'  
room_record_size = struct.calcsize(roomRecordFormat)

reservationRecordFormat = 'III20s10s10s20s20s20s20s'

reservation_record_size = struct.calcsize(reservationRecordFormat)
def get_thai_datetime():
    return get_current_datetime_readable()

def rooms():
    while True:
        clear_screen()
        print_header("🏢 Room Management System")
        
        room_options = {
            "1": "Create New Room",
            "2": "View All Rooms",
            "3": "View Room Details by ID",
            "4": "View Available Rooms",
            "5": "Update Room by ID",
            "6": "Change Status Room",
            "7": "Delete Room by ID",
            "8": "Auto Reset Room Status by End Time",
            "x": "Back to Admin Menu"
        }
        
        print_menu("Room Management", room_options)
        choice = get_user_input("Enter your choice")
        
        if choice == "1":
            clear_screen()
            print_header("➕ Create New Room")
            createRoom()
            pause_screen()
        elif choice == "2":
            clear_screen()
            print_header("📋 All Rooms")
            getRoomsData()
            pause_screen()
        elif choice == "3":
            clear_screen()
            print_header("🔍 View Room Details")
            viewRoomById()
            pause_screen()
        elif choice == "4":
            clear_screen()
            print_header("✅ Available Rooms")
            viewAvailableRooms()
            pause_screen()
        elif choice == "5":
            clear_screen()
            print_header("✏️ Update Room")
            updateRoomById()
            pause_screen()
        elif choice == "6":
            clear_screen()
            print_header("✏️ Change Status Room")
            getRoomsData()
            change_statusRoom()
            pause_screen()
        elif choice == "7":
            clear_screen()
            print_header("🗑️ Delete Room")
            deleteRoomById()
            pause_screen()
        elif choice == "8":
            clear_screen()
            print_header("🔄 Auto Reset System")
            cornToresetRoomStatusByEndtimeRequest()
            pause_screen()
        elif choice == "x" or choice == "X":
            break
        else:
            print_error("Invalid choice. Please try again.")
            pause_screen()
    return True


def createRoom():
    print_info("Please enter the room details")
    with open("rooms.dat", "ab") as f:
        roomId = f.tell() // struct.calcsize(roomRecordFormat) + 1
        roomName = get_user_input("Enter room name").encode('utf-8')
        type_options = {
            "1": "Conference Room",
            "2": "Meeting Room", 
            "3": "Training Room",
            "4": "Event Hall"
        }
        print_menu("Room Type Selection", type_options)
        room_type_choice = get_user_input("Enter your choice (1-4)")
        if room_type_choice in type_options:
            roomType = type_options[room_type_choice].encode('utf-8')
        else:
            print_warning("Invalid choice. Defaulting to Conference Room.")
            roomType = "Conference Room".encode('utf-8')
        status_options = {
            "1": "Available",
            "2": "Booked", 
            "3": "Under Maintenance"
        }
        print_menu("Room Status Selection", status_options)
        status_choice = get_user_input("Enter your choice (1-3)")
        if status_choice in status_options:
            status = status_options[status_choice].encode('utf-8')
        else:
            print_warning("Invalid choice. Defaulting to Available.")
            status = "Available".encode('utf-8')
        try:
            capacity = int(get_user_input("Enter room capacity"))
        except ValueError:
            print_warning("Invalid capacity. Defaulting to 10.")
            capacity = 10
        location = get_user_input("Enter room location").encode('utf-8')
        createdAt = get_thai_datetime().encode('utf-8')
        data = struct.pack(roomRecordFormat, roomId, roomName, roomType, capacity, status, location, createdAt)
        f.write(data)
        
        print_success(f"Room '{roomName.decode('utf-8')}' created successfully! 🎉")
        
def getRoomsData():
    try:
        with open("rooms.dat", "rb") as f:
            headers = ["ID", "Name", "Type", "Capacity", "Status", "Location", "Created"]
            column_widths = [5, 20, 15, 10, 15, 20, 20]
            
            print_table_header(headers, column_widths)
            
            room_count = 0
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                roomId, roomName, roomType, capacity, status, location, createdAt = struct.unpack(roomRecordFormat, bytes_read)
                created_date_parts = createdAt.decode('utf-8').rstrip(chr(0)).split()
                if len(created_date_parts) >= 3:
                    created_date = f"{created_date_parts[0]} {created_date_parts[1]} {created_date_parts[2]}"
                else:
                    created_date = createdAt.decode('utf-8').rstrip(chr(0))
                
                data = [
                    roomId,
                    roomName.decode('utf-8').rstrip(chr(0)),
                    roomType.decode('utf-8').rstrip(chr(0)),
                    capacity,
                    status.decode('utf-8').rstrip(chr(0)),
                    location.decode('utf-8').rstrip(chr(0)),
                    created_date
                ]
                print_table_row(data, column_widths)
                room_count += 1
            
            print_table_footer(column_widths)
            print_info(f"Total rooms: {room_count}")

    except FileNotFoundError:
        print_error("No rooms data found. Please create some rooms first.")


def updateRoomById():
    try:
        room_id = int(get_user_input("Enter the Room ID to update"))
        exists, room_data = roomExists(room_id)
        
        if not exists:
            print_error(f"Room ID {room_id} not found.")
            return
        
        print_info(f"Current details of Room ID {room_id}:")
        print(f"Name: {room_data[1].decode('utf-8').rstrip(chr(0))}")
        print(f"Type: {room_data[2].decode('utf-8').rstrip(chr(0))}")
        print(f"Capacity: {room_data[3]}")
        print(f"Status: {room_data[4].decode('utf-8').rstrip(chr(0))}")
        print(f"Location: {room_data[5].decode('utf-8').rstrip(chr(0))}")
        
        print("\n" + "─" * 50)
        print_info("Enter new values (leave blank to keep current):")
        
        new_name = get_user_input("Enter new name (current: " + room_data[1].decode('utf-8').rstrip(chr(0)) + ")")
        new_type = get_user_input("Enter new type (current: " + room_data[2].decode('utf-8').rstrip(chr(0)) + ")")
        new_capacity_str = get_user_input(f"Enter new capacity (current: {room_data[3]})")
        new_status = get_user_input("Enter new status (current: " + room_data[4].decode('utf-8').rstrip(chr(0)) + ")")
        new_location = get_user_input("Enter new location (current: " + room_data[5].decode('utf-8').rstrip(chr(0)) + ")")
        
        new_capacity = room_data[3]
        if new_capacity_str.strip():
            try:
                new_capacity = int(new_capacity_str)
                if new_capacity <= 0:
                    print_error("Capacity must be a positive number.")
                    return
            except ValueError:
                print_error("Invalid capacity. Please enter a valid number.")
                return
        
        rooms = []
        with open("rooms.dat", "rb") as f:
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                room = struct.unpack(roomRecordFormat, bytes_read)
                rooms.append(room)
        
        for i, room in enumerate(rooms):
            if room[0] == room_id:
                updated_room = (
                    room[0],
                    new_name.encode('utf-8') if new_name.strip() else room[1],
                    new_type.encode('utf-8') if new_type.strip() else room[2],
                    new_capacity,
                    new_status.encode('utf-8') if new_status.strip() else room[4],
                    new_location.encode('utf-8') if new_location.strip() else room[5],
                    room[6]
                )
                rooms[i] = updated_room
                break
        
        with open("rooms.dat", "wb") as f:
            for room in rooms:
                data = struct.pack(roomRecordFormat, *room)
                f.write(data)
        
        print_success(f"Room ID {room_id} updated successfully! ✅")
    
    except ValueError:
        print_error("Invalid Room ID. Please enter a valid number.")
    except FileNotFoundError:
        print_error("No rooms data found. Please create some rooms first.")
        
        
def viewRoomById():
    try:
        room_id = int(get_user_input("Enter the Room ID to view"))
        exists, room_data = roomExists(room_id)
        
        if exists:
            print_info(f"Room Details - ID: {room_id}")
            print(f"\n{'Field':<15} {'Value'}")
            print("─" * 40)
            print(f"{'Name':<15} {room_data[1].decode('utf-8').rstrip(chr(0))}")
            print(f"{'Type':<15} {room_data[2].decode('utf-8').rstrip(chr(0))}")
            print(f"{'Capacity':<15} {room_data[3]} people")
            print(f"{'Status':<15} {room_data[4].decode('utf-8').rstrip(chr(0))}")
            print(f"{'Location':<15} {room_data[5].decode('utf-8').rstrip(chr(0))}")
            print(f"{'Created':<15} {room_data[6].decode('utf-8').rstrip(chr(0))}")
        else:
            print_error(f"Room ID {room_id} not found.")
            
    except ValueError:
        print_error("Invalid Room ID. Please enter a valid number.")
    except FileNotFoundError:
        print_error("No rooms data found. Please create some rooms first.")

def viewAvailableRooms():
    try:
        with open("rooms.dat", "rb") as f:
            headers = ["ID", "Name", "Type", "Capacity", "Status", "Location", "Created"]
            column_widths = [5, 20, 15, 10, 15, 20, 20]
            print_table_header(headers, column_widths)
            found = False
            available_count = 0
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                roomId, roomName, roomType, capacity, status, location, createdAt = struct.unpack(roomRecordFormat, bytes_read)
                if status.decode('utf-8').rstrip(chr(0)) == "Available":
                    found = True
                    available_count += 1
                    created_date_parts = createdAt.decode('utf-8').rstrip(chr(0)).split()
                    if len(created_date_parts) >= 3:
                        created_date = f"{created_date_parts[0]} {created_date_parts[1]} {created_date_parts[2]}"
                    else:
                        created_date = createdAt.decode('utf-8').rstrip(chr(0))
                    data = [
                        roomId,
                        roomName.decode('utf-8').rstrip(chr(0)),
                        roomType.decode('utf-8').rstrip(chr(0)),
                        capacity,
                        status.decode('utf-8').rstrip(chr(0)),
                        location.decode('utf-8').rstrip(chr(0)),
                        created_date
                    ]
                    print_table_row(data, column_widths)
            
            print_table_footer(column_widths)
            
            if found:
                print_info(f"Available rooms: {available_count}")
            else:
                print_warning("No available rooms found.")
                
    except FileNotFoundError:
        print_error("No rooms data found. Please create some rooms first.")
        

def deleteRoomById():
    try:
        room_id = int(get_user_input("Enter the Room ID to delete"))
        exists, room_data = roomExists(room_id)
        
        if not exists:
            print_error(f"Room ID {room_id} not found.")
            return
        
        room_name = room_data[1].decode('utf-8').rstrip(chr(0))
        print_warning(f"You are about to delete Room: {room_name} (ID: {room_id})")
        
        confirm = get_user_input("Are you sure? This action cannot be undone (y/n)")
        if confirm.lower() != 'y':
            print_info("Deletion cancelled.")
            return
        
        rooms = []
        with open("rooms.dat", "rb") as f:
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                room = struct.unpack(roomRecordFormat, bytes_read)
                if room[0] != room_id:
                    rooms.append(room)
        
        with open("rooms.dat", "wb") as f:
            for room in rooms:
                data = struct.pack(roomRecordFormat, *room)
                f.write(data)
        
        print_success(f"Room ID {room_id} ({room_name}) deleted successfully! 🗑️")
        
    except ValueError:
        print_error("Invalid Room ID. Please enter a valid number.")
    except FileNotFoundError:
        print_error("No rooms data found. Please create some rooms first.") 
        
        
        
        
        
        
        
        
        
        
        
        
        
def Reservations():
    while True:
        clear_screen()
        print_header("📋 Booking Management System")
        
        booking_options = {
            "1": "View All Bookings",
            "2": "View Pending Bookings",
            "3": "Approve/Reject Booking",
            "x": "Back to Admin Menu"
        }
        
        print_menu("Booking Management", booking_options)
        choice = get_user_input("Enter your choice")
        
        if choice == "1":
            clear_screen()
            print_header("📋 All Bookings")
            viewBookingRequestAll()
            pause_screen()
        elif choice == "2":
            clear_screen()
            print_header("⏳ Pending Bookings")
            viewPendingRequest()
            pause_screen()
        elif choice == "3":
            clear_screen()
            print_header("✅ Approve/Reject Booking")
            viewPendingRequest()
            approveRequestById()
            pause_screen()
        elif choice == "x" or choice == "X":
            break
        else:
            print_error("Invalid choice. Please try again.")
            pause_screen()
    return True
    
    
    
def bookingRequest(current_user_id):
    print_info("Available rooms for booking:")
    viewAvailableRooms()
    
    print("\n" + "─" * 50)
    print_info("Please fill in your booking details")
    
    try:
        roomId = int(get_user_input("Enter Room ID to book"))
        
        is_available, message = isRoomAvailable(roomId)
        if not is_available:
            print_error(f"Cannot book room: {message}")
            return
        
        start_time_str = get_user_input("Enter start time (HH:MM)")
        end_time_str = get_user_input("Enter end time (HH:MM)")
        
        if not (len(start_time_str) == 5 and start_time_str[2] == ':' and 
                len(end_time_str) == 5 and end_time_str[2] == ':'):
            print_error("Invalid time format. Please use HH:MM format.")
            return
        
        start_hour, start_min = map(int, start_time_str.split(':'))
        end_hour, end_min = map(int, end_time_str.split(':'))
        
        if start_hour > end_hour or (start_hour == end_hour and start_min >= end_min):
            print_error("End time must be after start time.")
            return
        
        with open("reservations.dat", "ab") as f:
            RequestId = f.tell() // struct.calcsize(reservationRecordFormat) + 1
            userId = current_user_id
            RequestDate = get_thai_datetime().encode('utf-8')
            startTime = start_time_str.encode('utf-8')
            endTime = end_time_str.encode('utf-8')
            note = get_user_input("Enter any additional notes (optional)").encode('utf-8')
            createdAt = get_thai_datetime().encode('utf-8')
            updatedAt = get_thai_datetime().encode('utf-8')
            approved = "Pending".encode('utf-8')
            data = struct.pack(reservationRecordFormat, RequestId, roomId, userId, RequestDate, startTime, endTime, note, createdAt, updatedAt, approved)
            f.write(data)
            
            print_success(f"Booking request submitted for Room {roomId}! 🎉")
            print_info("Your request is pending admin approval.")
            
    except ValueError:
        print_error("Invalid input. Please enter valid numbers for Room ID and time.")
    except Exception as e:
        print_error(f"Error creating booking: {str(e)}")
        
        
def viewBookingRequestAll():
    try:
        with open("reservations.dat", "rb") as f:
            headers = ["ID", "Room", "User", "Date", "Start", "End", "Status"]
            column_widths = [8, 8, 8, 12, 8, 8, 12]
            
            print_table_header(headers, column_widths)
            
            booking_count = 0
            while True:
                bytes_read = f.read(reservation_record_size)
                if not bytes_read:
                    break
                RequestId, roomId, userId, RequestDate, startTime, endTime, note, createdAt, updatedAt, approved = struct.unpack(reservationRecordFormat, bytes_read)
                
                data = [
                    RequestId,
                    roomId,
                    userId,
                    RequestDate.decode('utf-8').rstrip(chr(0)),
                    startTime.decode('utf-8').rstrip(chr(0)),
                    endTime.decode('utf-8').rstrip(chr(0)),
                    approved.decode('utf-8').rstrip(chr(0))
                ]
                print_table_row(data, column_widths)
                booking_count += 1
            
            print_table_footer(column_widths)
            print_info(f"Total bookings: {booking_count}")
            
    except FileNotFoundError:
        print_error("No reservations data found.")
        
def getOwnRequest(current_user_id):
    try:
        with open("reservations.dat", "rb") as f:
            print(f"\n--- Reservations for User ID {current_user_id} ---")
            print(f"{'Request ID':<10} {'Room ID':<10} {'User ID':<10} {'Request Date':<20} {'Start Time':<10} {'End Time':<10} {'Note':<20} {'Created At':<20} {'Updated At':<20} {'Approved':<20}")
            print("-" * 130)
            found = False
            while True:
                bytes_read = f.read(reservation_record_size)
                if not bytes_read:
                    break
                RequestId, roomId, userId, RequestDate, startTime, endTime, note, createdAt, updatedAt, approved = struct.unpack(reservationRecordFormat, bytes_read)
                if userId == current_user_id:
                    found = True
                    print(f"{RequestId:<10} {roomId:<10} {userId:<10} {RequestDate.decode('utf-8').rstrip(chr(0)):<20} {startTime.decode('utf-8').rstrip(chr(0)):<10} {endTime.decode('utf-8').rstrip(chr(0)):<10} {note.decode('utf-8').rstrip(chr(0)):<20} {createdAt.decode('utf-8').rstrip(chr(0)):<20} {updatedAt.decode('utf-8').rstrip(chr(0)):<20} {approved.decode('utf-8').rstrip(chr(0)):<20}")
            if not found:
                print("No reservations found for your user ID.")
    except FileNotFoundError:
        print("No reservations data found.")
        
def viewPendingRequest():
    try:
        with open("reservations.dat", "rb") as f:
            print("\n--- Pending Reservations ---")
            print(f"{'Request ID':<10} {'Room ID':<10} {'User ID':<10} {'Request Date':<20} {'Start Time':<10} {'End Time':<10} {'Note':<20} {'Created At':<20} {'Updated At':<20} {'Approved':<20}")
            print("-" * 130)
            found = False
            while True:
                bytes_read = f.read(reservation_record_size)
                if not bytes_read:
                    break
                RequestId, roomId, userId, RequestDate, startTime, endTime, note, createdAt, updatedAt, approved = struct.unpack(reservationRecordFormat, bytes_read)
                if approved.decode('utf-8').rstrip(chr(0)) == "Pending":
                    found = True
                    print(f"{RequestId:<10} {roomId:<10} {userId:<10} {RequestDate.decode('utf-8').rstrip(chr(0)):<20} {startTime.decode('utf-8').rstrip(chr(0)):<10} {endTime.decode('utf-8').rstrip(chr(0)):<10} {note.decode('utf-8').rstrip(chr(0)):<20} {createdAt.decode('utf-8').rstrip(chr(0)):<20} {updatedAt.decode('utf-8').rstrip(chr(0)):<20} {approved.decode('utf-8').rstrip(chr(0)):<20}")
            if not found:
                print("No pending reservations found.")
    except FileNotFoundError:
        print("No reservations data found.")

def approveRequestById():
    try:
        request_id_input = input("Enter the Request ID to approve/reject: ")
        if not request_id_input.strip():
            print("Request ID cannot be empty.")
            return
        try:
            request_id = int(request_id_input)
        except ValueError:
            print("Invalid Request ID. Please enter a valid number.")
            return  
        requests = []
        found = False
        with open("reservations.dat", "rb") as f:
            while True:
                bytes_read = f.read(reservation_record_size)
                if not bytes_read:
                    break
                request = struct.unpack(reservationRecordFormat, bytes_read)
                requests.append(request)
        for i, request in enumerate(requests):
            if request[0] == request_id:
                found = True
                print(f"Current status of Request ID {request_id}: {request[9].decode('utf-8').rstrip(chr(0))}")
                new_status = input("Enter new status (Approved/Rejected): ").strip()
                if new_status in ["Approved", "Rejected"]:
                    updated_request = (
                        request[0],
                        request[1],
                        request[2],
                        request[3],
                        request[4],
                        request[5],
                        request[6],
                        request[7],
                        get_thai_datetime().encode('utf-8'),  # Update the UpdatedAt field
                        new_status.encode('utf-8')
                    )
                    requests[i] = updated_request
                    
                    room_id = request[1]
                    if new_status == "Approved":
                        if updateRoomStatus(room_id, "Booked"):
                            print(f"Room ID {room_id} status updated to 'Booked'.")
                        else:
                            print(f"Failed to update room status for Room ID {room_id}.")
                    elif new_status == "Rejected":
                        if updateRoomStatus(room_id, "Available"):
                            print(f"Room ID {room_id} status updated to 'Available'.")
                        else:
                            print(f"Failed to update room status for Room ID {room_id}.")
                    
                    break
                else:
                    print("Invalid status. Please enter either 'Approved' or 'Rejected'.")
                    return
        
        if not found:
            print(f"Request ID {request_id} not found.")
            return
        
        with open("reservations.dat", "wb") as f:
            for request in requests:
                data = struct.pack(reservationRecordFormat, *request)
                f.write(data)
        
        print(f"Request ID {request_id} updated successfully.")
    
    except FileNotFoundError:
        print("No reservations data found.")
        
def cornToresetRoomStatusByEndtimeRequest():
    try:
        with open("reservations.dat", "rb") as f:
            requests = []
            while True:
                bytes_read = f.read(reservation_record_size)
                if not bytes_read:
                    break
                request = struct.unpack(reservationRecordFormat, bytes_read)
                requests.append(request)
        
        current_datetime = datetime.datetime.now()
        current_date = current_datetime.strftime("%Y-%m-%d")
        current_time = current_datetime.strftime("%H:%M")
        
        updated_requests = []
        rooms_reset = []
        
        for request in requests:
            request_date_full = request[3].decode('utf-8').rstrip(chr(0))
            request_date = request_date_full.split()[0] if ' ' in request_date_full else request_date_full
            end_time = request[5].decode('utf-8').rstrip(chr(0))
            approved = request[9].decode('utf-8').rstrip(chr(0))
            
            if approved == "Approved":
                # เปรียบเทียบวันที่และเวลา
                reservation_date = datetime.datetime.strptime(request_date, "%Y-%m-%d").date()
                current_date_obj = current_datetime.date()
                
                if (reservation_date < current_date_obj or 
                    (reservation_date == current_date_obj and end_time <= current_time)):
                    
                    if updateRoomStatus(request[1], "Available"):
                        rooms_reset.append(request[1])
                    
                    updated_request = (
                        request[0],
                        request[1],
                        request[2],
                        request[3],
                        request[4],
                        request[5],
                        request[6],
                        request[7],
                        get_thai_datetime().encode('utf-8'),
                        "Completed".encode('utf-8')
                    )
                    updated_requests.append(updated_request)
                else:
                    updated_requests.append(request)
            else:
                updated_requests.append(request)
        
        with open("reservations.dat", "wb") as f:
            for request in updated_requests:
                data = struct.pack(reservationRecordFormat, *request)
                f.write(data)
        
        if rooms_reset:
            print(f"Room statuses have been reset to Available for rooms: {rooms_reset}")
        else:
            print("No rooms needed to be reset.")
    
    except FileNotFoundError:
        print("No reservations data found.")
    except Exception as e:
        print(f"Error occurred while resetting room statuses: {e}")

def roomExists(room_id):
    """Check if a room exists by room ID"""
    try:
        with open("rooms.dat", "rb") as f:
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                room = struct.unpack(roomRecordFormat, bytes_read)
                if room[0] == room_id:
                    return True, room  # Return True and room data
        return False, None
    except FileNotFoundError:
        return False, None

def isRoomAvailable(room_id):
    """Check if a room is available for booking"""
    exists, room_data = roomExists(room_id)
    if not exists:
        return False, "Room does not exist"
    
    status = room_data[4].decode('utf-8').rstrip(chr(0))
    if status != "Available":
        return False, f"Room is currently {status}"
    
    return True, "Room is available"

def updateRoomStatus(room_id, new_status):
    """Update the status of a room by room ID"""
    try:
        rooms = []
        found = False
        
        with open("rooms.dat", "rb") as f:
            while True:
                bytes_read = f.read(room_record_size)
                if not bytes_read:
                    break
                room = struct.unpack(roomRecordFormat, bytes_read)
                rooms.append(room)
        
        for i, room in enumerate(rooms):
            if room[0] == room_id:
                found = True
                updated_room = (
                    room[0],  # roomId
                    room[1],  # roomName
                    room[2],  # roomType
                    room[3],  # capacity
                    new_status.encode('utf-8'),  # status
                    room[5],  # location
                    room[6]   # createdAt
                )
                rooms[i] = updated_room
                break
        
        if found:
            with open("rooms.dat", "wb") as f:
                for room in rooms:
                    data = struct.pack(roomRecordFormat, *room)
                    f.write(data)
            return True
        else:
            print(f"Room ID {room_id} not found.")
            return False
    
    except FileNotFoundError:
        print("No rooms data found.")
        return False

def autoResetService():
   
    print("Starting Auto Reset Service...")
    cornToresetRoomStatusByEndtimeRequest()
    print("Auto Reset Service completed.")

def runScheduledReset():
    
    import threading
    import time
    
    def reset_worker():
        while True:
            try:
                
                time.sleep(60)
                cornToresetRoomStatusByEndtimeRequest()
            except KeyboardInterrupt:
                print("Scheduled reset service stopped.")
                break
            except Exception as e:
                print(f"Error in scheduled reset: {e}")
    
 
    reset_thread = threading.Thread(target=reset_worker, daemon=True)
    reset_thread.start()
    print("Scheduled reset service started. Running every 60 seconds...")
    return reset_thread


def change_statusRoom():
    """User interface wrapper for changing room status"""
    try:
        # Get room ID from user
        room_id = int(get_user_input("Enter the Room ID to change status"))
        
        # Check if room exists
        exists, room_data = roomExists(room_id)
        if not exists:
            print_error(f"Room ID {room_id} not found.")
            return
        
        # Show current room details
        current_status = room_data[4].decode('utf-8').rstrip(chr(0))
        print_info(f"Current details of Room ID {room_id}:")
        print(f"Name: {room_data[1].decode('utf-8').rstrip(chr(0))}")
        print(f"Type: {room_data[2].decode('utf-8').rstrip(chr(0))}")
        print(f"Current Status: {current_status}")
        print(f"Location: {room_data[5].decode('utf-8').rstrip(chr(0))}")
        
        # Status options
        print("\n" + "─" * 50)
        status_options = {
             "1": "Available",
            "2": "Booked", 
            "3": "Under Maintenance"
        }
        
        print_menu("Select New Status", status_options)
        status_choice = get_user_input("Enter your choice")
        
        if status_choice not in status_options:
            print_error("Invalid status choice.")
            return
        
        new_status = status_options[status_choice]
        
        # Confirm the change
        print(f"\nConfirm status change:")
        print(f"Room ID: {room_id}")
        print(f"Current Status: {current_status}")
        print(f"New Status: {new_status}")
        
        confirm = get_user_input("Confirm change? (y/n)").lower()
        if confirm != 'y' and confirm != 'yes':
            print_info("Status change cancelled.")
            return
        
        # Call the actual change function
        if change_statusRoom_internal(room_id, new_status):
            print_success(f"Room ID {room_id} status successfully changed to '{new_status}'")
        else:
            print_error("Failed to change room status.")
            
    except ValueError:
        print_error("Invalid Room ID. Please enter a valid number.")
    except Exception as e:
        print_error(f"An error occurred: {e}")


def change_statusRoom_internal(room_id, new_status):
        try:
            rooms = []
            found = False
            
            with open("rooms.dat", "rb") as f:
                while True:
                    bytes_read = f.read(room_record_size)
                    if not bytes_read:
                        break
                    room = struct.unpack(roomRecordFormat, bytes_read)
                    rooms.append(room)
            
            for i, room in enumerate(rooms):
                if room[0] == room_id:
                    found = True
                    updated_room = (
                        room[0],  # roomId
                        room[1],  # roomName
                        room[2],  # roomType
                        room[3],  # capacity
                        new_status.encode('utf-8'),  # status
                        room[5],  # location
                        room[6]   # createdAt
                    )
                    rooms[i] = updated_room
                    break
            
            if found:
                with open("rooms.dat", "wb") as f:
                    for room in rooms:
                        data = struct.pack(roomRecordFormat, *room)
                        f.write(data)
                return True
            else:
                print(f"Room ID {room_id} not found.")
                return False
        
        except FileNotFoundError:
            print("No rooms data found.")
            return False
        

        



if __name__ == "__main__":
    rooms()
    Reservations()