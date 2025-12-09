from flask import Flask ,render_template,request, redirect,url_for,session, send_file, jsonify
from sendb import *
from alert_scheduler import *

import os
from datetime import datetime
import os
from werkzeug.utils import secure_filename
import io
from flask import send_file
from datetime import datetime, timedelta
from calendar import month_abbr


UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}



abc = Flask(__name__)
abc.secret_key = 'your_secret_key'

abc.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@abc.route('/')
def face():
    return render_template("landing_page.html")


@abc.route('/products')
def product():
    return "This is a product page"

@abc.route('/template_example')
def template_one():
    return render_template('what_templates.html')

@abc.route('/template_num_2')
def template_two():
    return render_template('template_2.html')


@abc.route('/to_db')
def topy():
    return render_template('todo.html')

# @abc.route('/submit',methods = ['POST'])
# def towardsdb():
#     return render_template('sendb.py')

@abc.route('/sign_up')
def signingup():
    return render_template('signup.html')


@abc.route('/fetch_signedup',methods = ['POST'])
def gets_signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        phno = request.form['phno']


        sign_up(name,email,password,phno)

        return redirect(url_for('login'))
        

@abc.route('/login')
def login():
    return render_template('login.html')

@abc.route('/fetch_logged', methods = ['POST'])
def logging_in():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        login_successful,message = log_in(email, password)

        if login_successful:
            session['email'] = email
            return redirect(url_for('dashboard'))
            # return log_in(email,password)
        
        else:
            return message
        
    # return "successfully logged in"

# @abc.route('/dashboard')
    

@abc.route('/dashboard')
def dashboard():
    if 'email' in session:
        user_email = session['email']

        # conn = get_db_connection()
        # cursor = conn.cursor()
        # sql_query = "SELECT sno FROM users ORDER BY sno DESC LIMIT 1;"
        # cursor.execute(sql_query)

        
        # result = cursor.fetchone()
        # sno = result[0]
        # cursor.execute(sql_query)


        return render_template('dashboard.html', email = user_email)
    
    else:
        return redirect(url_for('login'))

@abc.route('/notifications')
def notifications():
    if 'email' in session:
        user_email = session['email']
        return render_template('notification_page.html', email = user_email)
    else:
        return render_template('login.html')


@abc.route('/get_notifications')
def get_notifications():
    if 'email' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("SELECT message, created_at FROM notifications ORDER BY created_at DESC")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify([
        {'text': row[0], 'timestamp': row[1].strftime('%Y-%m-%d %H:%M:%S')}
        for row in rows
    ])



@abc.route('/landing_page')
def landing_page():
    if 'email' in session:
        user_email = session['email']

        return render_template('logged_landing_page.html',email = user_email)
    else:
        return redirect(url_for('login'))
    

@abc.route('/admin_id')
def admin_id():
    if 'email' in session:
        user_email = session['email']
        return render_template('admin_id.html',email = user_email)
    else:
        return redirect(url_for('login'))


@abc.route('/share_profile')
def share_profile():
    if 'email' in session:
        user_email = session['email']
        conn = connection2()
        cursor = conn.cursor()
        cursor.execute("SELECT phno, license_no FROM medical_info WHERE email = %s", (user_email,))
        result = cursor.fetchone()
        cursor.execute("Select name from pymy.users where email = %s",(user_email,))
        result2 = cursor.fetchone()
        cursor.close()
        conn.close()

        if result:
            phno, license_no = result
            user_name = result2[0]
        else:
            phno = license_no = "Not Provided"

        return render_template('sharing_profile.html', email=user_email, phno=phno, license_no=license_no,name = user_name)
    else:
        return redirect(url_for('login'))

@abc.route('/info_form')
def info_form():
    if 'email' in session:
        user_email = session['email']
        return render_template('info_form.html',email = user_email)
    else:
        return redirect(url_for('login'))
    

@abc.route('/store_image/<email>')
def store_image(email):
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("SELECT photo FROM medical_info WHERE email = %s", (email,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result and result[0]:
        return send_file(
            io.BytesIO(result[0]),
            mimetype='image/jpeg',  # or 'image/png' depending on what you're storing
            as_attachment=False
        )
    return "Image not found", 404
        


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@abc.route('/submit_store_info', methods=['POST'])
def submit_store_info():
    if 'email' not in session:
        return redirect(url_for('login'))

    email = session['email']
    phno = request.form['phone']
    license_no = request.form['license']

    # Read image file as binary
    store_image = request.files.get('storeImage')
    image_data = store_image.read() if store_image else None

    conn = connection2()
    cursor = conn.cursor()

    # Insert or update the record
    sql = """
        INSERT INTO medical_info (email, phno, photo, license_no)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            phno = VALUES(phno),
            photo = VALUES(photo),
            license_no = VALUES(license_no)
    """
    cursor.execute(sql, (email, phno, image_data, license_no))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for('admin_id'))  # or any page you want


@abc.route('/inventory')
def inventory():
    if 'email' in session:
        user_email = session['email']
        conn = connection2()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, stock, price, min_stock, expiry_date FROM medicines")
        medicines = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('inventory.html',email = user_email,medicines = medicines)
    else:
        return redirect(url_for('login'))


@abc.route('/add', methods=['GET', 'POST'])
def add_medicine():
    if request.method == 'POST':
        name = request.form['name']
        source = request.form.get('source','')
        stock = int(request.form['stock'])
        min_stock = int(request.form['min_stock'])
        price = float(request.form['price'])
        expiry_date = request.form['expiry_date']

        conn = connection2()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO medicines (name, stock, price, min_stock, expiry_date) VALUES (%s, %s, %s, %s, %s)",
            (name, stock, price, min_stock, expiry_date)
        )
        conn.commit()
        cursor.close()
        conn.close()


        return redirect(url_for('dashboard'))
    #     if source == 'dashboard':
    #     else:
    #         return render_template('medicine_record.html')
    
    # return render_template('medicine_record.html')



@abc.route('/update/<int:medicine_id>', methods=['GET', 'POST'])
def update_medicine(medicine_id):
    if 'email' in session:
        user_email = session['email']
        conn = connection2()
        cursor = conn.cursor()

        if request.method == 'POST':
            name = request.form['name']
            stock = int(request.form['stock'])
            min_stock = int(request.form['min_stock'])
            price = float(request.form['price'])
            expiry_date = request.form['expiry_date']

            cursor.execute(
                "UPDATE medicines SET name=%s, stock=%s, price = %s, min_stock=%s, expiry_date=%s WHERE id=%s",
                (name, stock, price, min_stock, expiry_date, medicine_id)
            )
            conn.commit()
            cursor.close()
            conn.close()

            return redirect(url_for('inventory'))

        cursor.execute("SELECT * FROM medicines WHERE id = %s", (medicine_id,))
        medicine = cursor.fetchone()
        cursor.close()
        conn.close()

        return render_template('medicine_record.html', email = user_email, medicine=medicine)
    else:
        return redirect(url_for('login'))

@abc.route('/delete/<int:medicine_id>')
def delete_medicine(medicine_id):
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM medicines WHERE id = %s", (medicine_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('inventory'))


# @abc.route('/sales',methods = ['GET','POST'])
# def sales():
#     if 'email' in session:
        
#         conn = connection2()
#         cursor = conn.cursor()
#         user_email = session['email']

#         cursor.execute("SELECT * FROM meds.medicines")
#         medicines = cursor.fetchall()

#         if request.method == 'POST':
        
#             names = request.form.getlist('medicine_name[]')
#             prices = request.form.getlist('medicine_price[]')
#             quantities = request.form.getlist('medicine_quantity[]')
#             customername = request.form.get('customerName')
#             customercontact = request.form.get('customerContact')

#             items = []
#             total_amount = 0
#             errors = []


#             for name, price, quantity, selected_quantity in zip(names, prices, quantities, request.form.getlist('medicine_quantity[]')):
#                 selected_quantity = int(selected_quantity)
#                 if selected_quantity > 0:
                
#                     success = update_stock_from_alert_scheduler(name, selected_quantity,user_email)

#                     if success:
                    
#                         items.append((name, selected_quantity, float(price)))
#                         total_amount += selected_quantity * float(price)
#                     else:
                        
#                         errors.append(f"Not enough stock for {name}. Please reduce the quantity or select another medicine.")


#             if not errors:
            
#                 receipt_file_path = generate_receipt(session['email'], items, total_amount,customername,customercontact)


#                 return send_file(receipt_file_path, as_attachment=True)
#             else:
                
#                 return render_template('sales.html', medicines=medicines, errors=errors,email = user_email)

#         return render_template('sales.html', medicines=medicines)
#     else:
#         return redirect(url_for('login'))

@abc.route('/sales', methods=['GET', 'POST'])
def sales():
    if 'email' in session:
        conn = connection2()
        cursor = conn.cursor()
        user_email = session['email']

        cursor.execute("SELECT * FROM meds.medicines")
        medicines = cursor.fetchall()

        if request.method == 'POST':
            names = request.form.getlist('medicine_name[]')
            prices = request.form.getlist('medicine_price[]')
            quantities = request.form.getlist('medicine_quantity[]')
            customername = request.form.get('customerName')
            customercontact = request.form.get('customerContact')

            items = []
            total_amount = 0
            errors = []

            alerts = []  # <-- Add before the loop

            for name, price, quantity, selected_quantity in zip(names, prices, quantities, request.form.getlist('medicine_quantity[]')):
                selected_quantity = int(selected_quantity)
                if selected_quantity > 0:
                    success, stock_alerts = update_stock_from_alert_scheduler(name, selected_quantity, user_email)

                    if success:
                        float_price = float(price)
                        items.append((name, selected_quantity, float_price))
                        total_amount += selected_quantity * float_price

                        # Insert into sales_history table
                        cursor.execute("""
                            INSERT INTO meds.sales_history (
                                customer_name, customer_contact,
                                medicine_name, quantity, price_per_unit, total_price
                            ) VALUES ( %s, %s, %s, %s, %s, %s)
                        """, (customername, customercontact, name,
                              selected_quantity, float_price, selected_quantity * float_price))

                        alerts.extend(stock_alerts)  # collect stock alerts

                    else:
                        errors.append(f"Not enough stock for {name}. Please reduce the quantity or select another medicine.")


            conn.commit()
            if alerts:
                message = "Low Stock Alert:\n" + "\n".join(alerts)
                send_email_alert(message, user_email)
                log_notification(message)
            if not errors:
                receipt_file_path = generate_receipt(user_email, items, total_amount, customername, customercontact)
                return send_file(receipt_file_path, as_attachment=True)
            else:
                return render_template('sales.html', medicines=medicines, errors=errors, email=user_email)

        return render_template('sales.html', medicines=medicines)
    else:
        return redirect(url_for('login'))



@abc.route('/analytics')
def analytics():
    if 'email' in session:
        conn = connection2()
        cursor = conn.cursor()

        # Weekly income (last 7 days)
        cursor.execute("""
            SELECT SUM(total_price) FROM meds.sales_history
            WHERE purchase_date >= NOW() - INTERVAL 7 DAY
        """)
        weekly_income = cursor.fetchone()[0] or 0

        # Most purchased medicine
        cursor.execute("""
            SELECT medicine_name, SUM(quantity) AS total_sold
            FROM meds.sales_history
            GROUP BY medicine_name
            ORDER BY total_sold DESC
            LIMIT 1
        """)
        most_purchased = cursor.fetchone()
        most_medicine = most_purchased[0] if most_purchased else "N/A"
        most_qty = most_purchased[1] if most_purchased else 0

        # Least purchased medicine
        cursor.execute("""
            SELECT medicine_name, SUM(quantity) AS total_sold
            FROM meds.sales_history
            GROUP BY medicine_name
            HAVING total_sold > 0
            ORDER BY total_sold ASC
            LIMIT 1
        """)
        least_purchased = cursor.fetchone()
        least_medicine = least_purchased[0] if least_purchased else "N/A"
        least_qty = least_purchased[1] if least_purchased else 0

        # Medicine-wise sales summary
        cursor.execute("""
            SELECT medicine_name, SUM(quantity) AS total_units, SUM(total_price) AS total_revenue
            FROM meds.sales_history
            GROUP BY medicine_name
            ORDER BY total_units DESC
        """)
        medicine_wise_sales = cursor.fetchall()

        # Weekly chart data
        cursor.execute("""
            SELECT DATE(purchase_date) as day, SUM(total_price) as total
            FROM meds.sales_history
            WHERE purchase_date >= CURDATE() - INTERVAL 6 DAY
            GROUP BY day
            ORDER BY day
        """)
        weekly_data = cursor.fetchall()

        # === Prepare weekly labels ===
        date_today = datetime.now().date()
        sales_dict = {row[0]: float(row[1]) for row in weekly_data}
        weekly_labels = []
        weekly_sales = []
        for i in range(7):
            day = date_today - timedelta(days=6 - i)
            weekly_labels.append(day.strftime('%a'))
            weekly_sales.append(sales_dict.get(day, 0))

        # === Prepare monthly labels ===
        cursor.execute("""
            SELECT MONTH(purchase_date) AS month, SUM(total_price) AS total
            FROM meds.sales_history
            WHERE YEAR(purchase_date) = YEAR(CURDATE())
            GROUP BY month
            ORDER BY month
        """)
        monthly_data = cursor.fetchall()
        monthly_labels = [month_abbr[row[0]] for row in monthly_data]  # ['Jan', 'Feb', ...]
        monthly_sales = [float(row[1]) for row in monthly_data]

        # === Optionally prepare yearly data later ===

        return render_template('history.html',
                               weekly_income=weekly_income,
                               most_medicine="N/A",  # Optional
                               most_qty=0,
                               least_medicine="N/A",  # Optional
                               least_qty=0,
                               medicine_wise_sales=medicine_wise_sales,
                               weekly_labels=weekly_labels,
                               weekly_sales=weekly_sales,
                               monthly_labels=monthly_labels,
                               monthly_sales=monthly_sales)
    else:
        return redirect(url_for('login'))

@abc.route('/newdb', methods = ['POST'])
def newdb():
    if request.method == 'POST':
        result = request.form['sno']
        email = request.form['email']
        dbname = request.form['dbname']
        dbpass = request.form['dbpass']

        return createdb(dbname, dbpass, email,result)



@abc.route('/dblog')
def dblog():
    if 'email' in session:
        user_email = session['email']

        return render_template('dblogin.html', email = user_email)



@abc.route('/login_db',methods = ['POST'])
def login_db():
    if request.method == 'POST':
        dbname = request.form['dbname']
        password = request.form['password']
        email = request.form['email']
        #fetching logged in data of the user.

        return get_db(dbname,password,email)



@abc.route('/show_meds')
def show_meds():
        if 'email' in session:

            conn = get_db_connection()
            cursor = conn.cursor()
            
            user_email = session['email']
            sql_query = "select * from `meds`.`medication`;"
            cursor.execute(sql_query)

        
            result = cursor.fetchall()
            # sno = result
            # cursor.execute(sql_query)

            # print("Fetched rows: ",result)
            return render_template('show_tables.html', email = user_email,iter = result)
        else:
            return redirect(url_for('login'))



@abc.route('/get_medicine_names')
def get_medicine_names():
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM meds.medicines")
    names = [row[0] for row in cursor.fetchall()]
    return jsonify(names)   


@abc.route('/get_medicine_price')
def get_medicine_price():
    medicine_name = request.args.get('name')
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM meds.medicines WHERE name = %s", (medicine_name,))
    result = cursor.fetchone()
    if result:
        return jsonify({'price': result[0]})
    else:
        return jsonify({'price': None})
    

@abc.route('/purchase_medicines', methods=['GET', 'POST'])
def purchase_medicines():
    
    conn = get_db_connection()
    cursor = conn.cursor()


    cursor.execute("SELECT id, name, price, quantity FROM meds.medication")
    medicines = cursor.fetchall()

    if request.method == 'POST':
        
        names = request.form.getlist('medicine_name[]')
        prices = request.form.getlist('medicine_price[]')
        quantities = request.form.getlist('medicine_quantity[]')

        items = []
        total_amount = 0
        errors = []


        for name, price, quantity, selected_quantity in zip(names, prices, quantities, request.form.getlist('medicine_quantity[]')):
            selected_quantity = int(selected_quantity)
            if selected_quantity > 0:
                
                success = update_stock(name, selected_quantity)

                if success:
                    
                    items.append((name, selected_quantity, float(price)))
                    total_amount += selected_quantity * float(price)
                else:
                    
                    errors.append(f"Not enough stock for {name}. Please reduce the quantity or select another medicine.")


        if not errors:
            
            receipt_file_path = generate_receipt(session['email'], items, total_amount)


            return send_file(receipt_file_path, as_attachment=True)
        else:
            
            return render_template('purchase_medicines.html', medicines=medicines, errors=errors)

    return render_template('purchase_medicines.html', medicines=medicines)


@abc.route('/show_tables')
def show_tables():
    render_template('show_tables.html')


@abc.route('/enter_medicines')
def enter_medicines():
    return render_template('medicines_form.html') 


@abc.route('/submit_medicines', methods=['POST'])
def submit_medicines():
    
    names = request.form.getlist('medicine_name[]')
    prices = request.form.getlist('medicine_price[]')
    quantities = request.form.getlist('medicine_quantity[]')


    insert_medicines_to_db(names, prices, quantities)

    return redirect(url_for('show_meds'))





@abc.route('/logout')
def logout():
    session.pop('email', None)  
    return redirect(url_for('login'))



@abc.route('/submit',methods = ['POST'])
def towardsdb():
    if request.method == 'POST':
        
        name = request.form['name']
        phno = request.form['phno']


        insert_data_to_db(name, phno)


        return redirect(url_for('topy'))      

if __name__ == "__main__":
    abc.run(debug=True, port = 8000)



# deprecated for now. In this route we have to enter the medicine name, price and quantity on our own
# @abc.route('/make_purchase')
# def make_purchase():
#     if 'email' in session:
#         user_email = session['email']
#         return render_template('make_purchase.html',email = user_email)
#     else:
#         return redirect(url_for('login'))



# @abc.route('/submit_purchase', methods=['POST'])
# def submit_purchase():
#     if request.method == 'POST':
#         user_email = session['email']
#         items = []
#         total_amount = 0
        
        
#         names = request.form.getlist('medicine_name[]')
#         prices = request.form.getlist('medicine_price[]')
#         quantities = request.form.getlist('medicine_quantity[]')


#         for name, price, quantity in zip(names, prices, quantities):
#             price = float(price)
#             quantity = int(quantity)
#             items.append((name, quantity, price))
#             total_amount += price * quantity

    
    
#         receipt_file_path = generate_receipt(user_email, items, total_amount)


#         return send_file(receipt_file_path, as_attachment=True)
