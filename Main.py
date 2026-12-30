
# Student Management System

students = []

# 1. Unused variable
unused_value = 100

# 2. Duplicate code
def add_student(name, age):
    if name == "":
        print("Name is empty")
    students.append({"name": name, "age": age})


def register_student(name, age):
    if name == "":
        print("Name is empty")
    students.append({"name": name, "age": age})


# 3. Division by zero
def calculate_average(total, count):
    return total / count


# 4. Poor exception handling
def get_student(index):
    try:
        return students[index]
    except:
        return None


# 5. Hardcoded password
def login(username, password):
    if password == "admin123":
        return True
    return False


# 6. Unused parameter
def show_message(message, extra):
    print(message)


# 7. Unnecessary condition
def check_age(age):
    if age > 18:
        return True
    else:
        return True


# 8. Global variable modification
def update_students():
    global students
    students = []


# 9. Incorrect input validation
def update_age(age):
    if age >= 0:
        return age
    return -1


# 10. Main program
def main():
    add_student("Ahmed", 20)
    add_student("Mohamed", 22)

    print("Student List:")
    print(students)

    average = calculate_average(100, 0)
    print("Average:", average)

    print(get_student(10))

    print(login("admin", "admin123"))

    show_message("Welcome", 100)

    print(check_age(20))


if __name__ == "__main__":
    main()
