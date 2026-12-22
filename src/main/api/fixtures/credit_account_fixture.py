import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def credit_account(api_manager: ApiManager, create_credit_user: CreateUserCreditRequest):
    account = api_manager.user_steps.create_credit_account(create_credit_user)
    amount_credit_request = 5000
    termmonths_credit_request = 12

    credit_user = api_manager.user_steps.credit_request(
        create_credit_user,
        CreditRequest(accountId=account.id, amount=amount_credit_request, termMonths=termmonths_credit_request)
    )
    return credit_user, account