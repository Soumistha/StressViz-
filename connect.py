import psycopg2
import pandas as pd

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        port="2610",          # PostgreSQL port
        database="Stress_db",  # database name
        user="postgres",      # DB user
        password="Gudiya@2005"
    )
    return conn

def fetch_columns():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name='stress_data';")
    #query to get all the column names and its related info
    columns = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return columns

def fetch_data():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM stress_data;")
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    df = pd.DataFrame(rows, columns=columns)
    return df

def add_data(data_dict):
    """
    Inserts a new row into stress_data.
    data_dict: {'column1': value1, 'column2': value2, ...}
    """
    conn = get_connection()
    cur = conn.cursor()
    columns = ', '.join(data_dict.keys())
    placeholders = ', '.join(['%s'] * len(data_dict))
    values = list(data_dict.values())
    query = f"INSERT INTO stress_data ({columns}) VALUES ({placeholders})"
    cur.execute(query, values)
    conn.commit()
    cur.close()
    conn.close()

def run_custom_query(query):
    """
    Executes a custom SELECT query and returns a pandas DataFrame.
    """
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df
