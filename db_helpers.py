from dotenv import load_dotenv
import mysql.connector
import os

load_dotenv()

def get_connection():
    server = os.getenv("DB_SERVER", "localhost")
    database = os.getenv("DB_NAME", "")
    user = os.getenv("DB_USER", "")
    password = os.getenv("DB_PASSWORD", "")

    return mysql.connector.connect(
        host=server, 
        database=database, 
        user=user, 
        password=password
    )

def query_data():
    plants = get_plants()
    conn = get_connection()
    result = list()

    try:
        cursor = conn.cursor()

        for plant in plants:
            print(plant)

            cursor.execute("SELECT plant_name, moisture, timestamp FROM moisturelog WHERE plant_name = %s ORDER BY timestamp DESC LIMIT 200", (plant,))
            rows = cursor.fetchall()
            
            # Create a dictionary for this plant's data
            plant_data = {
                "plant_name": plant,
                "measurements": []
            }
            
            # Add each measurement to the plant's data
            for row in rows:
                measurement = {
                    "plant_name": row[0],
                    "moisture": row[1],
                    "timestamp": row[2]
                }
                plant_data["measurements"].append(measurement)
            
            # Add this plant's data to the result list
            result.append(plant_data)

        return result
    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return []
    finally:
        conn.close()

def get_plants():
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT plant_name FROM plants")
        rows = cursor.fetchall()

        result = list()

        for row in rows:
            result.append(row[0])

        return result
    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return []
    finally:
        conn.close()

def add_subscriber(chat_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO subscribers (chat_id) VALUES (%s)", (str(chat_id),))
        conn.commit()
        return True
    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return False
    finally:
        conn.close()

def remove_subscriber(chat_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM subscribers WHERE chat_id = %s", (str(chat_id),))
        conn.commit()
        
        row = cursor.rowcount
        if (row < 1 or not row):
            return False
        else:
            return True

    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return False
    finally:
        conn.close()

def is_subscriber(chat_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT chat_id FROM subscribers WHERE chat_id = %s", (str(chat_id),))
        row = cursor.fetchone()

        if not row:
            return False
        else:
            return True
    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return False
    finally:
        conn.close()

def get_subscribers():
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT chat_id FROM subscribers")
        rows = cursor.fetchall()
        return rows
    except mysql.connector.Error as e:
        print("Error querying data:", e)
        return []
    finally:
        conn.close()

if __name__ == "__main__":
    print(query_data())