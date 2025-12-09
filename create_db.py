import pymysql
import bcrypt
from flask import redirect,url_for

# Connect to MySQL server (replace with your MySQL credentials)
conn = pymysql.connect(
    host="localhost",   # or your database server's IP
    user="root",
    password="",
    db = "pymy"
)



def createdb(dbname, dbpass):
    # Ensure 'conn' is properly initialized
    cursor = conn.cursor()




    try:
        # Fetch the last 'sno' from the 'users' table
        sql_query = "SELECT sno FROM users ORDER BY sno DESC LIMIT 1;"
        cursor.execute(sql_query)
        result = cursor.fetchone()

        if result is None:  # Handle empty table case
            raise ValueError("No rows found in the 'users' table!")

        # Generate the database name dynamically
        store_db_name = f"{result[0]}_{dbname}"

        # Create the new database
        sql_query = f"CREATE DATABASE {store_db_name};"
        cursor.execute(sql_query)

        print(f"Database '{store_db_name}' created successfully!")
    except pymysql.Error as e:
        print(f"Database error: {e}")
        raise  # Re-raise the error for debugging
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        cursor.close()  # Always close the cursor

    return redirect(url_for('login'))



# name = input("Enter db name")
# dbpass = input("Enter db pass")

# createdb(name, dbpass)



# Close the conn
conn.close()
