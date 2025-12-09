import pymysql

# Function to get DB connection
def get_db_connection():
    try:
        return pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="meds",
            cursorclass=pymysql.cursors.Cursor
        )
    except pymysql.MySQLError as e:
        print(f"Database connection failed: {e}")
        return None

# Function to initialize the schema (run once)
def initialize_database():
    # conn = pymysql.connect(
    #     host="localhost",
    #     user="root",
    #     password="",
    #     cursorclass=pymysql.cursors.Cursor
    # )
    # cursor = conn.cursor()
    conn = get_db_connection()
    cursor = conn.cursor()


    # Create database
    # cursor.execute("CREATE DATABASE IF NOT EXISTS medical_store")
    cursor.execute("USE meds")

    # Create medicines table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicines (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        stock INT NOT NULL,
        min_stock INT NOT NULL,
        expiry_date DATE NOT NULL
    )
    """)

    # Create notifications table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notifications (
        id INT AUTO_INCREMENT PRIMARY KEY,
        message TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

# Optional: Run this function once when setting up
initialize_database()
