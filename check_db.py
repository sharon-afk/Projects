import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    cursor.execute("DESCRIBE tbl_user_register")
    columns = cursor.fetchall()
    for col in columns:
        print(col)
