import sqlite3
from employee import Employee


def create_table():
    c.execute(
        """CREATE TABLE employees
              (
              first text,
              last text,
              pay integer
              )
              """
    )


def insert_emp(emp: Employee):

    # c.execute(f"INSERT INTO employees VALUES(?, ?, ?)", (emp1.first, emp1.last, emp1.pay))

    with conn:
        c.execute(
            f"INSERT INTO employees VALUES(:first, :last, :pay)",
            {"first": emp.first, "last": emp.last, "pay": emp.pay},
        )


def get_emp_by_name(lastname: str):

    c.execute("SELECT * FROM employees WHERE last=?", (lastname,))
    print(c.fetchone())


def update_emp(emp: Employee, pay: int | float):

    with conn:
        c.execute(
            """UPDATE employees SET pay = :pay WHERE first = :first AND last = :last""",
            {"first": emp.first, "last": emp.last, "pay": pay},
        )


def remove_emp(emp: Employee):
    with conn:
        c.execute(
            "DELETE FROM employees WHERE first = :first AND last = :last",
            {"first": emp.first, "last": emp.last},
        )


conn = sqlite3.connect("employee.db")
c = conn.cursor()

# create_table()

emp1 = Employee("Moe Moe", "Myint", 1500000)
emp2 = Employee("Htwe Htwe", "Nyein", 1500000)
emp3 = Employee("Kyaw Sandar", "Htet", 1500000)


insert_emp(emp1)

# get_emp_by_name("Myint")

# remove_emp(emp1)

update_emp(emp1, pay=10)

get_emp_by_name("Myint")


conn.close()
