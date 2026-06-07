import sqlite3
from config import DATABASE_NAME

def get_connection():
    """
    Returns a connection to the SQLite database.
    """
    return sqlite3.connect(DATABASE_NAME)