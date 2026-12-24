import pytest

from src.main.api.generators.amount_generator import AmountGenerator
from src.main.api.models.up_account_request import UpAccountRequest


@pytest.fixture
def funded_accounts_request(api_manager, create_user_request):
    account1 = api_manager.user_steps.create_account(create_user_request)
    account1_amount = AmountGenerator.generate_deposit_amount()
    account2 = api_manager.user_steps.create_account(create_user_request)
    account2_amount = AmountGenerator.generate_deposit_amount()
    account1_up = api_manager.user_steps.up_account(
        create_user_request,
        UpAccountRequest(accountId=account1.id, amount=account1_amount),
    )
    account2_up = api_manager.user_steps.up_account(
        create_user_request,
        UpAccountRequest(accountId=account2.id, amount=account2_amount),
    )

    return account1_up, account2_up