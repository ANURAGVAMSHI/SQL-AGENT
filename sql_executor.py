from database import get_connection

def execute_sql(sql_query):
    """
    Executes a SQL query and returns the results.
    """

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(sql_query)

        # Fetch results
        rows = cursor.fetchall()

        conn.commit()

        return {
            "success": True,
            "data": rows
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }

    finally:
        conn.close()