


class Loan:
    def __init__(self, id_loan=None, date_loan=None, date_return=None, friend=None, object=None, state=None):
        self.id = id_loan
        self.loan_date = date_loan
        self.return_date = date_return
        self._friend = friend
        self._object = object
        self._state = state
        self.object_id = None
        self.user_id = None  # friend_id
        self.is_returned = 0
        self.object_name = None
        self.friend_name = None

    @property
    def id_loan(self):
        return self.id

    @id_loan.setter
    def id_loan(self, id_loan):
        self.id = id_loan

    @property
    def date_loan(self):
        return self._date_loan

    @date_loan.setter
    def date_loan(self, date_loan):
        self._date_loan = date_loan

    @property
    def date_return(self):
        return self._date_return

    @date_return.setter
    def date_return(self, date_return):
        self._date_return = date_return

    @property
    def friend(self):
        return self._friend

    @friend.setter
    def friend(self, friend):
        self._friend = friend

    @property
    def object(self):
        return self._object

    @object.setter
    def object(self, object):
        self._object = object

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, state):
        self._state = state
