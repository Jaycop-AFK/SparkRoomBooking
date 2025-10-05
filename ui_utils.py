import os
import sys
import datetime

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def print_header(title, width=60):
    print("=" * width)
    print(f"{title:^{width}}")
    print("=" * width)

def print_menu(title, options, width=50):
    print("\n" + "─" * width)
    print(f"│{title:^{width-2}}│")
    print("─" * width)
    
    for key, value in options.items():
        print(f"│ {key}. {value:<{width-6}}│")
    
    print("─" * width)

def print_info(message, width=50):
    print("\n" + "┌" + "─" * (width-2) + "┐")
    print(f"│ {message:<{width-4}} │")
    print("└" + "─" * (width-2) + "┘")

def print_success(message, width=50):
    print("\n" + "┌" + "─" * (width-2) + "┐")
    print(f"│ ✓ {message:<{width-6}} │")
    print("└" + "─" * (width-2) + "┘")

def print_error(message, width=50):
    print("\n" + "┌" + "─" * (width-2) + "┐")
    print(f"│ ✗ {message:<{width-6}} │")
    print("└" + "─" * (width-2) + "┘")

def print_warning(message, width=50):
    print("\n" + "┌" + "─" * (width-2) + "┐")
    print(f"│ ⚠ {message:<{width-6}} │")
    print("└" + "─" * (width-2) + "┘")

def get_user_input(prompt, width=50):
    print("\n" + "─" * width)
    return input(f"➤ {prompt}: ")

def pause_screen():
    input("\nPress Enter to continue...")

def print_table_header(headers, column_widths):
    total_width = sum(column_widths) + len(headers) + 1
    print("\n" + "┌" + "─" * (total_width-2) + "┐")
    
    header_row = "│"
    for i, header in enumerate(headers):
        header_row += f" {header:<{column_widths[i]-1}}│"
    print(header_row)
    
    separator = "├"
    for width in column_widths:
        separator += "─" * width + "┼"
    separator = separator[:-1] + "┤"
    print(separator)

def print_table_row(data, column_widths):
    row = "│"
    for i, item in enumerate(data):
        row += f" {str(item):<{column_widths[i]-1}}│"
    print(row)

def print_table_footer(column_widths):
    total_width = sum(column_widths) + len(column_widths) + 1
    print("└" + "─" * (total_width-2) + "┘")

def print_welcome():
    clear_screen()
    print("""
    ╔══════════════════════════════════════════════════╗
    ║                                                  ║
    ║        🏢  SparkRoom Booking System  🏢          ║
    ║                                                  ║
    ║              Welcome to our modern               ║
    ║            room reservation platform             ║
    ║                                                  ║
    ╚══════════════════════════════════════════════════╝
    """)

def format_datetime_readable(dt_string=None):
    if dt_string is None:
        dt = datetime.datetime.now()
    else:
        if isinstance(dt_string, str):
            try:
                dt = datetime.datetime.strptime(dt_string, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                try:
                    dt = datetime.datetime.strptime(dt_string.split()[0] + " " + dt_string.split()[1], "%Y-%m-%d %H:%M:%S")
                except:
                    dt = datetime.datetime.now()
        else:
            dt = dt_string
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    return f"{dt.day} {months[dt.month-1]} {dt.year} {dt.strftime('%H:%M:%S')}"

def get_current_datetime_readable():
    return format_datetime_readable()