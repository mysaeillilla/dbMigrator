from sqlalchemy import create_engine

server = "localhost"
database = "mydatabase"
username = "myuser"
password = "mypassword"

connection_string = (
    f"mssql+pyodbc://{username}:{password}@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
)

engine = create_engine(connection_string)

with engine.connect() as conn:
    result = conn.execute("SELECT 1")
    print(result.fetchone())