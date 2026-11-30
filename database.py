
import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="vicky@29",
            database="employee_db"
        )
        return conn

    except mysql.connector.Error as e:
        print("Database Connection Error:", e)
        return None


def create_table():

    conn = get_connection()

    if conn is None:
        return

    cur = None

    try:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                emp_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100),
                department VARCHAR(50),
                salary DECIMAL(10,2)
            )
        """)

        conn.commit()
        print("Employee table is ready.")

    except mysql.connector.Error as e:
        conn.rollback()
        print("Table Creation Error:", e)

    finally:
        if cur is not None:
            cur.close()

        conn.close()
