from database.db_connection import get_connection

def save_sensor_data(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensors (
            temperature REAL,
            vibration REAL,
            load REAL,
            rpm REAL
        )
    """)

    cursor.execute("INSERT INTO sensors VALUES (?, ?, ?, ?)",
                   (data.temperature, data.vibration, data.load, data.rpm))

    conn.commit()
    conn.close()
