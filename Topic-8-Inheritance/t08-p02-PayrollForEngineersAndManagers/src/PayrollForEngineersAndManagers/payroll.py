
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self):
        return self.base_salary


class Engineer(Employee):
    def __init__(self, name, base_salary, bonus_pct):
        super().__init__(name, base_salary)
        self.bonus_pct = bonus_pct

    def monthly_pay(self):
        bonus = self.base_salary * self.bonus_pct / 100
        return self.base_salary + bonus


class Manager(Employee):
    def __init__(self, name, base_salary, team_size):
        super().__init__(name, base_salary)
        self.team_size = team_size

    def monthly_pay(self):
        allowance = self.team_size * 2000
        return self.base_salary + allowance


# Main Program
engineer = Engineer('Asha', 80000, bonus_pct=10)
manager = Manager('Ravi', 100000, team_size=5)

print(engineer.monthly_pay())
print(manager.monthly_pay())
