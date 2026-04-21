class CaseManagementSystem:
    def __init__(self):
        self.cases = {}

    def add_case(self, case_id, case_data):
        self.cases[case_id] = case_data

    def get_case(self, case_id):
        return self.cases.get(case_id)

    def update_case(self, case_id, case_data):
        self.cases[case_id] = case_data

    def delete_case(self, case_id):
        del self.cases[case_id]
```

**agent.py**
```python