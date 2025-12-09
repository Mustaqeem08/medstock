# Import APScheduler to schedule periodic tasks
from flask_apscheduler import APScheduler

# Import PyMySQL to interact with the MySQL database
import pymysql

# Import function to send email alerts
from send_notif import send_email_alert

# Import datetime modules to handle date logic
from datetime import datetime, timedelta

# Create an instance of APScheduler
scheduler = APScheduler()

# Function to get a connection to the MySQL database
def connection2():
    return pymysql.connect(
        host="localhost",
        user="root",      # Replace with your MySQL username
        password="",  # Replace with your MySQL password
        database="meds",  # Name of the database
        cursorclass=pymysql.cursors.Cursor
    )

# Function to log a notification into the 'notifications' table
def log_notification(message):
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notifications (message) VALUES (%s)", (message,))
    conn.commit()
    cursor.close()
    conn.close()

# Function to check for medicines that are low in stock
# def check_stock(medicine_name, user_email):
#     conn = connection2()
#     cursor = conn.cursor()
#     # cursor.execute("SELECT name FROM medicines WHERE name = %s", (medicine_name))
#     # low_stock = cursor.fetchall()
#     # print("Low stock items:", low_stock)
#     cursor.execute("""
#         SELECT name FROM medicines 
#         WHERE name = %s AND stock < min_stock
#     """, (medicine_name,))
    
#     understocked = cursor.fetchall()

#     if understocked:
#         message = "Low Stock Alert: \n"
#         for med in understocked:
#             message += f"{med[0]} is running low!\n"

#         print("Triggering email alert...")
#         send_email_alert(message, user_email)
#         log_notification(message)
#     else:
#         print("No low stock medicines found.")

#     cursor.close()
#     conn.close()

def check_stock(medicine_name):
    conn = connection2()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name FROM medicines 
        WHERE name = %s AND stock < min_stock
    """, (medicine_name,))
    
    understocked = cursor.fetchall()
    cursor.close()
    conn.close()

    messages = []
    for med in understocked:
        messages.append(f"{med[0]} is below minimum stock level!")

    return messages



# Function to check for medicines that will expire within 30 days
def check_expiry():
    conn = connection2()
    cursor = conn.cursor()
    today = datetime.now().date()
    future_date = today + timedelta(days=30)
    cursor.execute("SELECT name FROM medicines WHERE expiry_date BETWEEN %s AND %s", (today, future_date))
    expiring = cursor.fetchall()
    message = "Expiry Alert: "
    for med in expiring:
        message = message + f"{med[0]} is expiring soon!\n"
    send_email_alert(message)
    log_notification(message)
    cursor.close()
    conn.close()

# def update_stock_from_alert_scheduler(medicine_name, quantity,user_email):
#     # Connect to the database
#     conn = connection2()
#     cursor = conn.cursor()

#     # Get the current stock quantity of the medicine
#     cursor.execute("SELECT stock FROM meds.medicines WHERE name = %s", (medicine_name,))
#     stock_quantity = cursor.fetchone()

#     if stock_quantity:
#         current_stock = stock_quantity[0]
        
#         # Ensure there is enough stock
#         if current_stock >= quantity:
#             new_quantity = current_stock - quantity
#             cursor.execute("UPDATE meds.medicines SET stock = %s WHERE name = %s", (new_quantity, medicine_name))
#             conn.commit()
#             check_stock(medicine_name, user_email)
#             cursor.close()
#             conn.close()
#             return True
#         else:
#             cursor.close()
#             conn.close()
#             return False  # Not enough stock
#     else:
#         cursor.close()
#         conn.close()
#         return False  # Medicine not found

def update_stock_from_alert_scheduler(medicine_name, quantity, user_email):
    conn = connection2()
    cursor = conn.cursor()

    cursor.execute("SELECT stock FROM medicines WHERE name = %s", (medicine_name,))
    stock_quantity = cursor.fetchone()

    if stock_quantity:
        current_stock = stock_quantity[0]
        if current_stock >= quantity:
            new_quantity = current_stock - quantity
            cursor.execute("UPDATE medicines SET stock = %s WHERE name = %s", (new_quantity, medicine_name))
            conn.commit()
            cursor.close()
            conn.close()

            # Only return stock alert info, don't send email yet
            return True, check_stock(medicine_name)
        else:
            cursor.close()
            conn.close()
            return False, []
    else:
        cursor.close()
        conn.close()
        return False, []


# Schedule the stock check job to run every 6 hours
# scheduler.add_job(id='check_stock', func=check_stock, trigger='interval', hours=10)

# Schedule the expiry check job to run daily at midnight
# scheduler.add_job(id='check_expiry', func=check_expiry, trigger='cron', hour=0, minute=0)
