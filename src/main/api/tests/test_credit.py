from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.models.credit_table import Credit

from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.mark.api
class TestCredit:
    def test_credit_request_positive(self, api_manager: ApiManager, create_credit_user: CreateUserCreditRequest, db_session: Session):
        account = api_manager.user_steps.create_credit_account(create_credit_user)
        amount_credit_request = 5000
        termmonths_credit_request = 12

        response = api_manager.user_steps.credit_request(
            create_credit_user,
            CreditRequest(accountId=account.id, amount=amount_credit_request, termMonths=termmonths_credit_request)
        )

        db_response = db_session.query(Credit).filter(Credit.account_id == response.id).first()
        assert account.id == response.id
        assert response.amount == amount_credit_request
        assert db_response is not None
        assert db_response.amount == amount_credit_request

    def test_credit_request_negative(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        account = api_manager.user_steps.create_account(create_user_request)
        amount_credit_request = 5000
        termmonths_credit_request = 12

        response = api_manager.user_steps.credit_request_negative(
            create_user_request,
            CreditRequest(accountId=account.id, amount=amount_credit_request, termMonths=termmonths_credit_request)
        )
        db_response = db_session.query(Credit).filter(Credit.account_id == account.id).first()
        assert response.status_code == HTTPStatus.FORBIDDEN
        assert db_response is None
