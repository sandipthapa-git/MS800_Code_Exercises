import sqlite3
from db_constants import (
    ADD_STUDENT_QUERY,
    CREATE_TABLE_QUERY,
    DB_NAME,
    DELETE_STUDENT_QUERY,
    GET_STUDENT_BY_NAME_QUERY,
    UPDATE_STUDENT_QUERY,
)

# create a reusable function to execute queries so that 
# we don't have to keep on connecting and closing in each functions
def execute_query(query, params=(), fetch=False):
    connection = sqlite3.connect(DB_NAME)
    try:
        cursor = connection.cursor()
        cursor.execute(query, params)
        if fetch:
            return cursor.fetchall()
        connection.commit()
        return cursor.rowcount
    except sqlite3.Error as e:  
        print(f"Error executing query: {e}")
    finally:
        connection.close()

# Initiialize the database to create the students table if it doesn't exist
def init_db():
    execute_query(CREATE_TABLE_QUERY)

# CRUD functions
# Create
def add_student(name, address, age):
    rows_affected = execute_query(ADD_STUDENT_QUERY, (name, address, age))
    print(f"Rows affected: {rows_affected}")
    if rows_affected is not None:
        print(f"Student {name} added successfully.")

# Update
def update_student(id, address, age):
    rows_affected = execute_query(UPDATE_STUDENT_QUERY, (address,age,id))
    if rows_affected == 0:
        print(f"No student with ID {id} found.")
    elif rows_affected is not None:
        print(f"Student with ID {id} updated successfully.")

# Delete
def delete_student(id):
    rows_affected = execute_query(DELETE_STUDENT_QUERY, (id,))
    if rows_affected == 0:
        print(f"No student with ID {id} found.")
    elif rows_affected is not None:
        print(f"Student with ID {id} deleted successfully.")

# Retrieve
def get_student_by_name(name):
    result = execute_query(GET_STUDENT_BY_NAME_QUERY, (name,), fetch=True)
    if not result:
        print(f"No student with name {name} found.")
    else:
        for student in result:
            print(f"ID: {student[0]}, Name:{student[1]}, Address:{student[2]}, Age:{student[3]}")

# CLI menu
def main():
    # create table at first
    init_db()            

    # Keep on showing the menu until user chooses to exit
    while True:
        print("\n".join([
            "=" * 30,
            "YOOBEE STUDENT DATABASE",
            "=" * 30,
            "1. Add a new student",
            "2. Update a student",
            "3. Delete a student",
            "4. Get a student by name",
            "5. Exit",
            "=" * 30,
        ]))
        command=input("Enter your choice (1-5): ").strip()

        # Add student
        if command == '1':
            name = input("Enter student name: ").strip()
            address = input("Enter student address: ").strip()
            try:
                age = int(input("Enter student age: ").strip())
                add_student(name, address, age)
            except ValueError:
                print("Invalid input. Age must be a whole number.")    
        # Update student
        elif command =="2":
            try:
                id =int(input("Enter student ID to update: ").strip())
                address = input("Enter new address: ").strip()
                age = int(input("Enter new age:").strip())
                update_student(id, address, age)
            except ValueError:
                print("Invalid input. ID and age must be whole numbers.")
        # Delete student
        elif command =="3":
            try:
                id = int(input("Enter student ID to delete: ").strip())
                delete_student(id)
            except ValueError:
                print("Invalid input. ID must be a whole number.")
        # Get student by name
        elif command =="4":
            name = input("Enter student name to search: ").strip()
            get_student_by_name(name)
        # Exit
        elif command =="5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# main function to run the script
if __name__ == "__main__":
    main()