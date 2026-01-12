import pymysql
import time
import os

def wait_for_db():
    host = os.getenv("DB_HOST", "database")
    user = os.getenv("DB_USER", "user")
    password = os.getenv("DB_PASSWORD", "password")
    dbname = os.getenv("DB_NAME", "health_db")

    print(f"Waiting for database at {host}...")
    start_time = time.time()
    
    while True:
        try:
            conn = pymysql.connect(host=host, user=user, password=password, database=dbname)
            conn.close()
            print("Database is up! Starting backend...")
            break
        except Exception:
            if time.time() - start_time > 30:
                print("Database took too long. Exiting.")
                exit(1)
            time.sleep(1)

if __name__ == "__main__":
    wait_for_db()