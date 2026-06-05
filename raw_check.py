import os
import django
import sys
from django.db import connection

sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

def raw_check():
    with connection.cursor() as cursor:
        print("Raw SQL Table Check...")
        
        # Check tbl_daily_task
        cursor.execute("SELECT * FROM tbl_daily_task")
        rows = cursor.fetchall()
        print(f"Total Dailies: {len(rows)}")
        for r in rows:
            print(f"  Row: {r}")
            
        # Check tbl_todo_task
        cursor.execute("SELECT * FROM tbl_todo_task")
        rows = cursor.fetchall()
        print(f"Total To-Dos: {len(rows)}")
        for r in rows:
            print(f"  Row: {r}")

if __name__ == "__main__":
    raw_check()
