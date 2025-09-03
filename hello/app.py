from flask import Flask
import pyodbc
import os

app = Flask(__name__)

@app.route('/')
def index():
    try:
        server = 'mssql'
        database = 'master'
        username = 'sa'
        password = os.environ.get("SA_PASSWORD")  # from secret

        conn = pyodbc.connect(
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={server};DATABASE={database};UID={username};PWD={password}"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        row = cursor.fetchone()
        return f"Connected to SQL Server!<br>Version: {row[0]}"
    except Exception as e:
        return f"Database connection failed: {e}"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
