from repository.LoanRepository import LoanRepository

class LoanService:
    def __init__(self):
        self.loan_repository = LoanRepository()

    def save_loan(self, loan):
        return self.loan_repository.save(loan)

    def get_all_loans(self):
        return self.loan_repository.find_all()

    def get_loan_by_id(self, id):
        return self.loan_repository.find_by_id(id)