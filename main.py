
import os
import sys
import shutil
import subprocess
from dotenv import load_dotenv

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# ==========================================
# SQL FILE PATHS
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CREATE_FILE = os.path.join(BASE_DIR, "create_schema.sql")
DROP_FILE = os.path.join(BASE_DIR, "drop_schema.sql")
CHECK_FILE = os.path.join(BASE_DIR, "check_schema.sql")
SEED_FILE = os.path.join(BASE_DIR, "seed.sql")

# ==========================================
# EXECUTE SQL FILE
# ==========================================
def execute_sql_file(sql_file: str, database: bool = True):

    if not os.path.exists(sql_file):
        print(f"\nERROR: SQL file not found: {sql_file}")
        return

    if not DB_USER:
        print("\nERROR: Database username missing in .env")
        return

    if not DB_PASSWORD:
        print("\nERROR: Database password missing in .env")
        return

    mysql_path = shutil.which("mysql")

    if not mysql_path:
        print("\nERROR: MySQL client not found in PATH.")
        print("Install MySQL client using:")
        print("sudo apt install mysql-client")
        return

    print("\n==========================================")
    print("        MYSQL SQL EXECUTOR")
    print("==========================================")

    print(f"Host     : {DB_HOST}")
    print(f"Port     : {DB_PORT}")
    print(f"User     : {DB_USER}")
    print(f"SQL File : {sql_file}")

    # Set MySQL password through environment
    env = os.environ.copy()
    env["MYSQL_PWD"] = DB_PASSWORD

    command = [
        mysql_path,
        "--default-character-set=utf8mb4",
        "--show-warnings",
        "--host=" + DB_HOST,
        "--port=" + DB_PORT,
        "--user=" + DB_USER,
    ]

    try:

        print("\nExecuting SQL file...\n")

        with open(sql_file, "r", encoding="utf-8") as sql:

            result = subprocess.run(
                command,
                env=env,
                stdin=sql,
                text=True,
                capture_output=True
            )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

        if result.returncode == 0:

            print("\n==========================================")
            print("        EXECUTION SUCCESSFUL")
            print("==========================================")

        else:

            print("\n==========================================")
            print("        EXECUTION FAILED")
            print("==========================================")

            print(f"Exit Code: {result.returncode}")

    except KeyboardInterrupt:
        print("\nExecution interrupted by user.")

    except Exception as error:
        print(f"\nERROR: {error}")


# ==========================================
# DATABASE OPERATION MENU
# ==========================================
def main():

    while True:

        print("\n")
        print("==========================================")
        print("       DATABASE MANAGER")
        print("==========================================")

        print("\nSelect an operation:\n")

        print("1. Create Schema")
        print("2. Drop Schema")
        print("3. Check Schema")
        print("4. Seed Database")
        print("5. Exit")

        print("\n==========================================")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":

            print("\nSelected: CREATE SCHEMA")
            execute_sql_file(CREATE_FILE)

        elif choice == "2":

            print("\nSelected: DROP SCHEMA")

            confirm = input(
                "\nWARNING: This operation may permanently delete "
                "database objects."
                "\nAre you sure? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                # Do not select the database because the SQL file
                # may contain DROP DATABASE statements.
                execute_sql_file(DROP_FILE, database=False)
            else:
                print("\nDrop operation cancelled.")

        elif choice == "3":

            print("\nSelected: CHECK SCHEMA")
            execute_sql_file(CHECK_FILE)

        elif choice == "4":

            print("\nSelected: SEED DATABASE")
            execute_sql_file(SEED_FILE)

        elif choice == "5":

            print("\nExiting Database Manager...")
            sys.exit(0)

        else:

            print("\nInvalid choice! Please select 1-5.")

        input("\nPress Enter to return to the main menu...")


# ==========================================
# MAIN
# ==========================================
if __name__ == "__main__":
    main()
