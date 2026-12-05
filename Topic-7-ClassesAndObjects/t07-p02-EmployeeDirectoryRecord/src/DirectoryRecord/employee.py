
class Employee:
    def __init__(self, emp_id, name, dept, salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self):
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self):
        return (
            f"Employee(emp_id={self.emp_id}, "
            f"name='{self.name}', "
            f"dept='{self.dept}', "
            f"salary={self.salary})"
        )


# Main Program
e = Employee(101, 'Asha', 'Engineering', 80000)

print(e)
print(repr(e))
