import csv


class InvalidSalaryError(Exception):
    """Raised when an employee or manager is initialized with a negative salary."""
    pass


def bonus(salary, rate=0.1, *extras, **options):
    """Return salary * rate + sum(extras), capped if options['cap'] is provided."""
    total = (salary * rate) + sum(extras)
    cap = options.get("cap")
    if cap is not None and total > cap:
        return cap
    return total


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name} | Monthly Salary: {self.salary} | Annual: {self.annual_salary()}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name} | Monthly Salary: {self.salary} | Team Size: {self.team_size}"


def load_employees(filepath="data/employees.csv"):
    records = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append({
                "id": int(row["id"].strip()),
                "name": row["name"].strip(),
                "department": row["department"].strip(),
                "salary": int(row["salary"].strip()),
                "city": row["city"].strip(),
            })
    return records


if __name__ == "__main__":
    employees = load_employees()

    # 1. Test bonus() with *extras and **options (cap)
    print("Bonus (uncapped):", bonus(60000, 0.1, 2000, 1500))
    print("Bonus (capped at 7000):", bonus(60000, 0.1, 2000, 1500, cap=7000))

    # 2. Test Employee and Manager classes
    emp = Employee("Arun", 30000)
    mgr = Manager("Karthik", 90000, team_size=8)
    print(emp.get_details())
    print(mgr.get_details())

    # 3. List comprehension: names with salary > 50000
    above_50k = [e["name"] for e in employees if e["salary"] > 50000]
    print("Above 50000:", above_50k)

    # 4. map + lambda: 10% raise
    raised_salaries = list(map(lambda e: (e["name"], round(e["salary"] * 1.10, 2)), employees))
    print("10% Raise:", raised_salaries)

    # 5. filter: keep Chennai employees
    chennai_names = [e["name"] for e in filter(lambda e: e["city"] == "Chennai", employees)]
    print("Chennai:", chennai_names)

    # 6. Loop with continue (skip salary 0) and break (stop after first salary > 85000)
    sample_salaries = [30000, 0, 45000, 60000, 90000, 52000]
    processed = []
    for sal in sample_salaries:
        if sal == 0:
            continue
        processed.append(sal)
        if sal > 85000:
            break
    print("Processed salaries (skip 0, break > 85000):", processed)

    # 7. Custom exception InvalidSalaryError with try / except / finally
    try:
        bad_emp = Employee("TestUser", -500)
    except InvalidSalaryError as err:
        print(f"Error: {err}")
    finally:
        print("Transaction finished")