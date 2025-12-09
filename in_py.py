import pymysql

# Connect to the MySQL database
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='',
    db='blue_planet'
)

if conn:
    print("Successfully Connected")
try:
    with conn.cursor() as cursor:
        # Execute query
        cursor.execute("Show Tables;")
        result = cursor.fetchall()
        print(f"{result}")


finally:
    conn.close()



# Package Version 
# ---------------------- ----------- 
# attrs 24.3.0 
# beautifulsoup4 4.12.3 
# certifi 2024.12.14 
# cffi 1.17.1 
# charset-normalizer 3.4.1 
# distlib 0.3.9 exceptiongroup 1.2.2 
# filelock 3.17.0 
# h11 0.14.0 
# idna 3.10 
# mysql-connector-python 9.2.0 
# outcome 1.3.0.post0 
# packaging 24.2 
# pip 23.0.1 
# platformdirs 4.3.6 
# pycparser 2.22 
# PySocks 1.7.1 
# python-dotenv 1.0.1 
# requests 2.32.3 
# selenium 4.27.1 
# setuptools 65.5.0 
# sniffio 1.3.1 
# sortedcontainers 2.4.0 
# soupsieve 2.6 
# trio 0.28.0 
# trio-websocket 0.11.1 
# typing_extensions 4.12.2 
# urllib3 2.3.0 
# virtualenv 20.29.3 
# webdriver-manager 4.0.2 
# websocket-client 1.8.0 
# wsproto 1.2.0