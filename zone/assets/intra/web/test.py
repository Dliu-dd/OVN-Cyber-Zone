import time
import os

import pymysql


DB_USER = os.getenv('MYSQL_USER', 'user')
DB_PASSWD = os.getenv('MYSQL_PASSWD', 'user')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'database')

for _ in range(1000):
    try:
        connection = pymysql.connect(
            host=DB_HOST, user=DB_USER, password=DB_PASSWD, database=DB_NAME)
        connection.close()
        break
    except Exception as e:
        time.sleep(1)
