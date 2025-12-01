import logging


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
file_handler = logging.FileHandler("employee.log")
logger.addHandler(file_handler)
formatter = logging.Formatter("%(asctime)s : %(levelname)s: %(name)s : %(message)s")
file_handler.setFormatter(formatter)


class Employee:
    def __init__(self, first: str, last: str, pay: int):
        self.first = first
        self.last = last
        self.pay = pay

        logger.info(f"Created Employee: {self.fullname} - {self.email}")

    @property
    def email(self):
        return f"{self.first.replace(' ', '')}.{self.last.replace(' ', '')}@email.com"

    @property
    def fullname(self):
        return f"{self.first} {self.last}"

    def __repr__(self) -> str:
        return f"Employee(first='{self.first}', last='{self.last}', pay={self.pay})"
