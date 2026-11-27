import os

import mysql.connector


def get_db_connection():
    try:
        mydb = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            user=os.getenv("DB_USERNAME"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        cursor = mydb.cursor()
        return mydb, cursor
    except mysql.connector.Error as err:
        print(err)
        raise

def close_db_connection(mydb, cursor):
    if cursor:
        cursor.close()
    if mydb and mydb.is_connected():
        mydb.close()