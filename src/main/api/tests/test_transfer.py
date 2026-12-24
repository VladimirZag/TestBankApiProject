import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.configs.config import Config
from src.main.api.db.models.account_table import Account
from src.main.api.generators.amount_generator import AmountGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.up_account_response import UpAccountResponse


@pytest.mark.api
class TestTransfer:
    def test_transfer_positive(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                               db_session: Session,
                               funded_accounts_request: tuple[UpAccountResponse, UpAccountResponse]):
        account1, account2 = funded_accounts_request
        transfer_amount = AmountGenerator.generate_transfer(account1.balance)
        api_manager.user_steps.transfer(
            create_user_request,
            TransferRequest(fromAccountId=account1.id, toAccountId=account2.id, amount=transfer_amount),
        )
        account1_after = db_session.query(Account).filter_by(id=account1.id).first()
        account2_after = db_session.query(Account).filter_by(id=account2.id).first()

        assert account1_after is not None, "Нет аккаунта отправителся"
        assert account2_after is not None, "Нет аккаунта получателя"
        assert account1_after.balance == account1.balance - transfer_amount, "Балланс аккаунта отправителя после отправления средств отличается"
        assert account2_after.balance == account2.balance + transfer_amount, "Балланс аккаунта получателя после отправления средств отличается"

    def test_transfer_negative(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                               db_session: Session,
                               funded_accounts_request: tuple[UpAccountResponse, UpAccountResponse]):
        account1, account2 = funded_accounts_request
        transfer_amount = AmountGenerator.generate_transfer_wrong()
        api_manager.user_steps.transfer_negative(
            create_user_request,
            TransferRequest(fromAccountId=account1.id, toAccountId=account2.id, amount=transfer_amount),
        )
        account1_after = db_session.query(Account).filter_by(id=account1.id).first()
        account2_after = db_session.query(Account).filter_by(id=account2.id).first()

        with allure.step("Проверка балансов"):
            allure.attach(f"Балансы до перевода: {account1.balance}, {account2.balance}\n"
                          f"Балансы после перевода: {account1_after.balance}, {account2_after.balance}",
                          "Балансы", allure.attachment_type.TEXT
                          )

        assert account1_after is not None, "Нет аккаунта отправителся"
        assert account2_after is not None, "Нет аккаунта получателя"
        assert account1_after.balance == account1.balance, "Балланс аккаунта отправителя после отправления средств не должен менятся"
        assert account2_after.balance == account2.balance, "Балланс аккаунта получателя после отправления средств не должен менятся"
