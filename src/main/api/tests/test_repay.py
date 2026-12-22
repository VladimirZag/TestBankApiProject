from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.models.repay_request import RepayRequest


@pytest.mark.api
class TestRepay:
    def test_repay_positive(self, api_manager: ApiManager, create_credit_user: CreateUserCreditRequest,
                            credit_account: tuple[CreditResponse, CreateBankAccountResponse], db_session: Session):
        credit_user, account = credit_account
        repayment = 5000
        response = api_manager.user_steps.repay_credit(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        db_response = db_session.query(Transaction).filter(Transaction.credit_id == response.creditId).first()

        assert response.creditId == credit_user.creditId
        assert credit_user.amount == response.amountDeposited
        assert db_response is not None
        assert db_response.credit_id == response.creditId
        assert db_response.amount == response.amountDeposited

    def test_repay_negative(self, api_manager: ApiManager, create_credit_user: CreateUserCreditRequest,
                            credit_account: tuple[CreditResponse, CreateBankAccountResponse], db_session: Session):
        credit_user, account = credit_account

        repayment = 5000
        api_manager.user_steps.repay_credit(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        response = api_manager.user_steps.repay_credit_negative(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        db_response = db_session.query(Account).filter_by(id=account.id).first()

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, response.text
        assert db_response is not None
        assert db_response.balance == account.balance
