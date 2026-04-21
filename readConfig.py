import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

db_server = os.getenv("DB_SERVER")
db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")

print(db_server, db_name,db_user)