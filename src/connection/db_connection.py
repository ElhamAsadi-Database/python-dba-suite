
import json
import pyodbc

class DBConnection:
    def __init__(self, config_path="config/db_config.json"):
        with open(config_path, "r") as f:
            cfg = json.load(f)

        self.conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={cfg['server']};"
            f"DATABASE={cfg['database']};"
            f"UID={cfg['username']};"
            f"PWD={cfg['password']};"
            "TrustServerCertificate=yes;"
        )

    def connect(self):
        return pyodbc.connect(self.conn_str)
