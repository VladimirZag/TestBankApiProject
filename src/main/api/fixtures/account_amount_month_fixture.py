import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.amount_generator import AmountGenerator
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def account_amount_month(api_manager: ApiManager, user_with_account: CreateBankAccountResponse, create_user_request: CreateUserRequest):
    account = user_with_account
    amount_credit_request = AmountGenerator.generate_amount_credit_request_repayment()
    termmonths_credit_request = AmountGenerator.generate_termmonths_credit_request()
    return account, amount_credit_request, termmonths_credit_request, create_user_request