import random


class AmountGenerator:
    amount_credit_repayment = random.randint(5000, 15000)
    MIN_DEPOSIT = 1000
    MAX_DEPOSIT = 9000
    MIN_TRANSFER = 500
    MAX_TRANSFER = 10000

    @classmethod
    def generate_amount_credit_request_repayment(cls):
        return cls.amount_credit_repayment

    @staticmethod
    def generate_termmonths_credit_request():
        return random.randint(1, 12)

    @classmethod
    def generate_deposit_amount(cls) -> int:
        return random.randint(cls.MIN_DEPOSIT, cls.MAX_DEPOSIT)

    @classmethod
    def generate_wrong_deposit_amount(cls) -> int:
        return random.randint(1, cls.MIN_DEPOSIT - 1)

    @classmethod
    def generate_transfer(cls, balance: int) -> int:
        if balance < cls.MIN_TRANSFER:
            raise ValueError(f"Balance must be at least {cls.MIN_TRANSFER}")
        return random.randint(cls.MIN_TRANSFER, min(balance, cls.MAX_TRANSFER))

    @classmethod
    def generate_transfer_wrong(cls) -> int:
        return random.randint(1, cls.MIN_TRANSFER - 1)
