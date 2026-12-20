# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 3 - Object-Oriented Programming in Python
# Question Number : 3.2 - University Employee & Payroll System
# ==============================================================================

"""Polymorphic university payroll system using inheritance and method overriding."""


class Employee:
    """Base class for university employees."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        """Return monthly salary."""
        return self.base_salary

    def display_info(self) -> str:
        """Return formatted employee summary."""
        return (
            f"{self.emp_id:<8} {self.name:<20} {self.department:<16} "
            f"{self.__class__.__name__:<18} Rs. {self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff with HRA, DA, and annual performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 0.20,
        da_pct: float = 0.15,
        bonus: float = 5000.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    """Visiting/part-time staff paid by hourly rate * hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    """University intern paid a fixed stipend scaled by attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        fixed_stipend: float,
        attendance_factor: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=fixed_stipend)
        self.attendance_factor = max(0.0, min(1.0, attendance_factor))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def generate_payroll_report(employees: list) -> None:
    """Print polymorphic monthly payroll report and total expenditure."""
    print("================================================================================")
    print("                UNIVERSITY MONTHLY PAYROLL REPORT                             ")
    print("  Student: Manjeet Kumar | ERP: RU-25-11746 | Unit 3 - Q3.2                    ")
    print("================================================================================")
    print(f"{'ID':<8} {'Name':<20} {'Department':<16} {'Role':<18} {'Net Salary':>14}")
    print("-" * 80)

    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 80)
    print(f"Total Employees          : {len(employees)}")
    print(f"Total Monthly Expenditure: Rs. {total_expenditure:,.2f}")
    print("================================================================================")


def main() -> None:
    staff = [
        FullTimeEmployee("E101", "Dr. Ananya Verma", "Computer Sci", 65000.0, bonus=8000.0),
        FullTimeEmployee("E102", "Prof. Rajesh Nair", "Mathematics", 58000.0, bonus=6000.0),
        PartTimeEmployee("E201", "Neha Kapoor", "Physics", hourly_rate=950.0, hours_worked=42),
        PartTimeEmployee("E202", "Vikram Joshi", "English", hourly_rate=800.0, hours_worked=36),
        Intern("E301", "Manjeet Kumar", "AI & Data Lab", fixed_stipend=18000.0, attendance_factor=0.95),
        Intern("E302", "Riya Sen", "Robotics Lab", fixed_stipend=15000.0, attendance_factor=0.88),
    ]
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()
