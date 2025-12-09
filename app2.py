from flask import Flask ,render_template,request, redirect,url_for
from alert_scheduler import *
# from sendb import *



app = Flask(__name__)

# Initialize and start the APScheduler within the Flask app
scheduler.init_app(app)
scheduler.start()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/medicines')
def medicines():
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, stock, price,min_stock, expiry_date FROM medicines")
    medicines = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('medicines.html', medicines=medicines)


@app.route('/add', methods=['GET', 'POST'])
def add_medicine():
    if request.method == 'POST':
        name = request.form['name']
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

        return redirect(url_for('medicines'))

    return render_template('add_medicine.html')

@app.route('/update/<int:medicine_id>', methods=['GET', 'POST'])
def update_medicine(medicine_id):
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

        return redirect(url_for('medicines'))

    cursor.execute("SELECT * FROM medicines WHERE id = %s", (medicine_id,))
    medicine = cursor.fetchone()
    cursor.close()
    conn.close()

    return render_template('update_medicine.html', medicine=medicine)


@app.route('/delete/<int:medicine_id>')
def delete_medicine(medicine_id):
    conn = connection2()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM medicines WHERE id = %s", (medicine_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('medicines'))


@app.route('/notifications')
def notifications():
    conn = connection2()
    cursor = conn.cursor()
    # check_stock()
    cursor.execute("SELECT message, created_at FROM notifications ORDER BY created_at DESC")
    notifications = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('notifications.html', notifications=notifications)




if __name__ == '__main__':
    app.run(debug=True)
