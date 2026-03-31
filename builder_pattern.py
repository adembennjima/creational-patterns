from dataclasses import dataclass, field
from typing import Optional


# 1. The Product
@dataclass
class Employee:
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    department: str = ""
    position: str = ""
    salary: float = 0.0
    start_date: str = ""
    manager_id: Optional[int] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    has_parking: bool = False
    has_laptop: bool = False
    has_vpn_access: bool = False
    has_admin_rights: bool = False
    office_location: Optional[str] = None
    contract_type: str = "permanent"


# 2. The Builder
class EmployeeBuilder:
    def __init__(self):
        self._employee = Employee()

    def with_name(self, first: str, last: str) -> "EmployeeBuilder":
        self._employee.first_name = first
        self._employee.last_name = last
        return self

    def with_email(self, email: str) -> "EmployeeBuilder":
        if not email or "@" not in email:
            raise ValueError("Valid email is required")
        self._employee.email = email
        return self

    def with_job(self, department: str, position: str, salary: float) -> "EmployeeBuilder":
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self._employee.department = department
        self._employee.position = position
        self._employee.salary = salary
        return self

    def with_start_date(self, date: str) -> "EmployeeBuilder":
        self._employee.start_date = date
        return self

    def with_manager(self, manager_id: int) -> "EmployeeBuilder":
        self._employee.manager_id = manager_id
        return self

    def with_contact(self, phone: str = None, address: str = None, emergency: str = None) -> "EmployeeBuilder":
        self._employee.phone = phone
        self._employee.address = address
        self._employee.emergency_contact = emergency
        return self

    def with_equipment(self, laptop: bool = False, parking: bool = False) -> "EmployeeBuilder":
        self._employee.has_laptop = laptop
        self._employee.has_parking = parking
        return self

    def with_access(self, vpn: bool = False, admin: bool = False) -> "EmployeeBuilder":
        self._employee.has_vpn_access = vpn
        self._employee.has_admin_rights = admin
        return self

    def with_office(self, location: str) -> "EmployeeBuilder":
        self._employee.office_location = location
        return self

    def with_contract(self, contract_type: str) -> "EmployeeBuilder":
        self._employee.contract_type = contract_type
        return self

    def build(self) -> Employee:
        if not self._employee.first_name or not self._employee.last_name:
            raise ValueError("Name is required")
        if not self._employee.email:
            raise ValueError("Email is required")
        return self._employee


# 3. Preset Builder for Developers
class DeveloperBuilder(EmployeeBuilder):
    def __init__(self, first: str, last: str, email: str):
        super().__init__()
        self.with_name(first, last)
        self.with_email(email)
        self.with_equipment(laptop=True, parking=False)
        self.with_access(vpn=True, admin=True)
        self.with_contract("permanent")


# Test
if __name__ == "__main__":
    # Fluent creation
    employee = (
        EmployeeBuilder()
        .with_name("John", "Doe")
        .with_email("john.doe@company.com")
        .with_job("Engineering", "Senior Developer", 75000)
        .with_start_date("2024-01-15")
        .with_contact(phone="+33612345678")
        .with_equipment(laptop=True, parking=False)
        .with_access(vpn=True, admin=True)
        .with_office("Paris HQ")
        .build()
    )
    print("Employee:", employee)

    # Preset for developer
    dev = DeveloperBuilder("Jane", "Smith", "jane.smith@company.com").build()
    print("Developer:", dev)

    # Intern with minimal config
    intern = (
        EmployeeBuilder()
        .with_name("Bob", "Martin")
        .with_email("bob.martin@company.com")
        .with_job("Marketing", "Intern", 15000)
        .with_start_date("2024-02-01")
        .with_manager(42)
        .with_equipment(laptop=True, parking=False)
        .with_access(vpn=False, admin=False)
        .with_office("Paris HQ")
        .with_contract("internship")
        .build()
    )
    print("Intern:", intern)