import mysql.connector
import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

def get_connection():
    try:
        # These variables are pulled from your .env file for security
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        
        if connection.is_connected():
            return connection
            
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None