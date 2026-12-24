from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.db.models.account_table import Account
from src.main.api.generators.amount_generator import AmountGenerator
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.up_account_request import UpAccountRequest


@pytest.mark.api
class TestUpDeposit:
    def test_up_deposit_positive(self, api_manager: ApiManager, user_with_account: CreateBankAccountResponse,
                                 create_user_request: CreateUserRequest, db_session: Session):
        account = user_with_account
        amount = AmountGenerator.generate_deposit_amount()
        response = api_manager.user_steps.up_account(
            create_user_request,
            UpAccountRequest(accountId=account.id, amount=amount),
        )
        db_response = db_session.query(Account).filter(Account.id == response.id).first()
        assert response.id == account.id, "Id аккаунта не совпадает с ответом от сервера"
        assert response.balance == account.balance + amount, "Баланс пополненного аккаунта не совпадает с ответом от сервера"
        assert db_response is not None, "Аккаунта нет в БД"
        assert db_response.id == response.id, "Id аккаунта не совпадает с ответом от БД"
        assert db_response.balance == response.balance, "Баланс аккаунта от сервера не совпалает с балансом в БД"

    def test_up_account_negative(
            self, api_manager: ApiManager, create_user_request: CreateUserRequest,
            user_with_account: CreateBankAccountResponse, db_session: Session
    ):
        account = user_with_account
        amount = AmountGenerator.generate_wrong_deposit_amount()
        response = api_manager.user_steps.up_account_negative(
            create_user_request,
            UpAccountRequest(accountId=account.id, amount=amount),
        )
        assert response.status_code == HTTPStatus.BAD_REQUEST, "Негативный тест выполнился или другая ошибка"
        account_after = AccountCrudDb.get_account_by_id(db_session, account.id)
        assert account_after is not None, "Аккаунта нет в БД"
        assert account_after.balance == account.balance, "Баланс аккаунта БД не равен балансу аккаунта до пополнения"
