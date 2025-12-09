import pymysql
import bcrypt
from flask import render_template,redirect,url_for

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
from datetime import datetime


# db_config = {
#     'host': 'localhost',
#     'user': 'root',         
#     'password': '', 
#     'database': 'users'  
# }


# def get_db_connection():
#     return pymysql.connect(
#         host=db_config['host'],
#         user=db_config['user'],
#         password=db_config[''],
#         database=db_config['users']
#     )

def get_db_connection():
        
        return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        db='pymy'
    )

def insert_data_to_db(name, phno):
    
    conn = get_db_connection()
    cursor = conn.cursor()


    query = "INSERT INTO users (name, phno) VALUES (%s, %s)"
    cursor.execute(query, (name, phno))


    conn.commit()
    cursor.close()
    conn.close()


def sign_up(name, email, password,phno):

    conn = get_db_connection()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    query = "insert into users (name, email, phno, pass) values (%s,%s,%s,%s)"
    cursor.execute(query,(name,email,phno,hashed_password))

    conn.commit()
    cursor.close()
    conn.close()

def log_in(email, password):


    conn = get_db_connection()
    cursor = conn.cursor()

    with conn.cursor() as cursor:
        sql_query = "SELECT pass FROM users WHERE email = %s"
        cursor.execute(sql_query, (email))
        stored_password = cursor.fetchone()

    if stored_password and bcrypt.checkpw(password.encode('utf-8'), stored_password[0].encode('utf-8')):
        # return True, "Login successful!"
        # return redirect(url_for('show_meds'))
        conn.close()
        return True, "Login successful!"
    else:
        conn.close()
        return False, "Invalid username or password."


def createdb(dbname, dbpass, email,result):

    conn = get_db_connection()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(dbpass.encode('utf-8'), bcrypt.gensalt())
    try:
        
        # sql_query = "SELECT sno FROM users ORDER BY sno DESC LIMIT 1;"
        # cursor.execute(sql_query)
        # result = cursor.fetchone()
        if result is None:  # Handle empty table case
            raise ValueError("No rows found in the 'users' table!")
        

        sql_query = "UPDATE users SET db = %s WHERE email = %s;"
        cursor.execute(sql_query, (hashed_password.decode('utf-8'), email))

        store_db_name = f"{result}_{dbname}"
        
        sql_query = f"CREATE DATABASE {store_db_name};"
        cursor.execute(sql_query)
        print(f"Database '{store_db_name}' created successfully!")
    except pymysql.Error as e:
        print(f"Database error: {e}")
        raise  
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        cursor.close()  
    return redirect(url_for('dblog'))


def get_db(dbname, password, email):

    conn = get_db_connection()
    cursor = conn.cursor()

    with conn.cursor() as cursor:
        sql_query = "SELECT db FROM users WHERE email = %s"
        cursor.execute(sql_query, (email))
        stored_password = cursor.fetchone()
        
        with conn.cursor() as cursor:
            sql_query = "show databases like %s;"
            cursor.execute(sql_query,(dbname))
            result = cursor.fetchone()

    if stored_password and bcrypt.checkpw(password.encode('utf-8'), stored_password[0].encode('utf-8')) and result:
        return "Login successful!"
        # return render_template()
    else:
        return "Invalid dbname or password."
    

def get_tables(email):


    conn = get_db_connection()
    cursor = conn.cursor

    with conn.cursor() as cursor:
        sql_query = "select * from meds"
        cursor.execute(sql_query)

        result = cursor.fetchall()
        conn.close()
        return redirect(url_for('show_meds'))


def insert_medicines_to_db(names, prices, quantities):
    conn = get_db_connection()
    cursor = conn.cursor()

    for name, price, quantity in zip(names, prices, quantities):
        try:
            price = float(price)
            query = "INSERT INTO meds.medication (name, price, quantity) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, price, quantity))
        except pymysql.MySQLError as e:
            print(f"Error inserting medicine {name}: {e}")
            conn.rollback()


    conn.commit()
    cursor.close()
    conn.close()


def update_stock(medicine_name, quantity):
    # Connect to the database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Get the current stock quantity of the medicine
    cursor.execute("SELECT quantity FROM meds.medication WHERE name = %s", (medicine_name,))
    stock_quantity = cursor.fetchone()

    if stock_quantity:
        current_stock = stock_quantity[0]
        
        # Ensure there is enough stock
        if current_stock >= quantity:
            new_quantity = current_stock - quantity
            cursor.execute("UPDATE meds.medication SET quantity = %s WHERE name = %s", (new_quantity, medicine_name))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        else:
            cursor.close()
            conn.close()
            return False  # Not enough stock
    else:
        cursor.close()
        conn.close()
        return False  # Medicine not found


RECEIPT_DIR = os.path.join(os.getcwd(), 'receipts')

# Ensure the directory exists
# if not os.path.exists(RECEIPT_DIR):
#     os.makedirs(RECEIPT_DIR)

def generate_receipt(user_email, items, total_amount, customername, customercontact):
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    import os
    from datetime import datetime

    receipt_filename = f"{user_email}_{datetime.now().strftime('%Y%m%d%H%M%S')}_receipt.pdf"
    receipt_filepath = os.path.join(RECEIPT_DIR, receipt_filename)

    c = canvas.Canvas(receipt_filepath, pagesize=letter)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 750, "Receipt")

    c.setFont("Helvetica", 12)
    y = 730
    c.drawString(30, y, f"Customer Name: {customername}")
    y -= 20
    c.drawString(30, y, f"Customer Contact: {customercontact}")
    y -= 20
    c.drawString(30, y, f"Email: {user_email}")
    y -= 20
    c.drawString(30, y, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Table headers
    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(30, y, "Item")
    c.drawString(200, y, "Quantity")
    c.drawString(300, y, "Price")
    # c.drawString(400, y, "Total")

    # Items
    c.setFont("Helvetica", 12)
    y -= 20
    total_cost = 0
    for item, quantity, price in items:
        c.drawString(30, y, item)
        c.drawString(200, y, str(quantity))
        c.drawString(300, y, f"Rs.{price:.2f}")
        item_total = quantity * price
        # c.drawString(400, y, f"Rs.{item_total:.2f}")
        total_cost += item_total
        y -= 20

    # Total
    c.setFont("Helvetica-Bold", 12)
    c.drawString(30, y - 10, f"Total: Rs.{total_cost:.2f}")

    c.save()

    return receipt_filepath
