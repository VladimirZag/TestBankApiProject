from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.models.credit_table import Credit
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse

from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.mark.api
class TestCredit:
    def test_credit_request_positive(self, api_manager: ApiManager, user_with_credit_account: tuple[
        CreateBankAccountResponse, int, int, CreateUserCreditRequest], db_session: Session):
        account, amount_credit_request, termmonths_credit_request, credit_user = user_with_credit_account
        response = api_manager.user_steps.credit_request(
            credit_user,
            CreditRequest(accountId=account.id, amount=amount_credit_request, termMonths=termmonths_credit_request)
        )

        db_response = db_session.query(Credit).filter(Credit.account_id == response.id).first()
        assert account.id == response.id, "Id аккаунта не совпадает с ответом от сервера"
        assert response.amount == amount_credit_request, "Сумма запроса не совпадает с ответом от сервера"
        assert db_response is not None, "Кредит не появился в БД"
        assert db_response.amount == amount_credit_request, "Сумма запроса не совпадает с ответом от БД"

    def test_credit_request_negative(self, api_manager: ApiManager, account_amount_month: tuple[
        CreateBankAccountResponse, int, int, CreateUserRequest], db_session: Session):
        account, amount_credit_request, termmonths_credit_request, user_request = account_amount_month

        response = api_manager.user_steps.credit_request_negative(
            user_request,
            CreditRequest(accountId=account.id, amount=amount_credit_request, termMonths=termmonths_credit_request)
        )
        db_response = db_session.query(Credit).filter(Credit.account_id == account.id).first()
        assert response.status_code == HTTPStatus.FORBIDDEN, "Негативная проверка выполнилась или другая ошибка"
        assert db_response is None, "В БД появился запрос на кредит"
