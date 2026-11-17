class Organization:
    def __init__(self, ceo_id: str):
        self.employees = {}
        self.ceo_id = ceo_id
        self.employees[ceo_id] = None

    def add_employee(self, employee_id: str, manager_id: str) -> None:
        if employee_id in self.employees:
            raise ValueError("Employee already exists")
        self.employees[employee_id] = manager_id

    def lowest_common_ancestor(self, first_id: str, second_id: str) -> str | None:
        if first_id not in self.employees or second_id not in self.employees:
            return None
        if first_id == second_id:
            return first_id
        original_first_id = first_id
        while first_id != None:
            if first_id == second_id:
                return first_id
            first_id = self.employees[first_id]
        while second_id != None:
            if first_id == second_id:
                return first_id
            second_id = self.employees[second_id]
        return None
    

#                 CEO
#        ENG               OPS
#    ANA     BEN        CARL
