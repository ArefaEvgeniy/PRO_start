class MySQLConnection:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def __enter__(self):
        print("Connecting to MySQL database...")
        connection = f"Connected to MySQL database '{self.database}' on host '{self.host}' as user '{self.user}'"
        return connection

    def __exit__(self, exc_type, exc_value, traceback):
        print("Committing changes to MySQL database...")
        print("Closing MySQL database connection...")
        return True


with MySQLConnection(3059, "admin", "12345678", "TestDB") as f:
    print("....")
    print(f)
    print("....")

print("End of the code")
