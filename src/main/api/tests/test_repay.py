from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction
from src.main.api.generators.amount_generator import AmountGenerator
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.models.repay_request import RepayRequest


@pytest.mark.api
class TestRepay:
    def test_repay_positive(self, api_manager: ApiManager, create_credit_user: CreateUserCreditRequest,
                            credit_account: tuple[CreditResponse, CreateBankAccountResponse], db_session: Session):
        credit_user, account = credit_account
        repayment = AmountGenerator.generate_amount_credit_request_repayment()
        response = api_manager.user_steps.repay_credit(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        db_response = db_session.query(Transaction).filter(Transaction.credit_id == response.creditId).first()

        assert response.creditId == credit_user.creditId, "Другое Id кредита у сервера"
        assert credit_user.amount == response.amountDeposited, "Сумма погашения от сервера другая"
        assert db_response is not None, "В БД нет такого Id кредита"
        assert db_response.credit_id == response.creditId, "В БД не сопадает Id кредита с ответом от сервера"
        assert db_response.amount == response.amountDeposited, "Сумма погашения в БД не совпадает с суммой погашения от сервера"

    def test_repay_negative(self, api_manager: ApiManager, create_credit_user: CreateUserCreditRequest,
                            credit_account: tuple[CreditResponse, CreateBankAccountResponse], db_session: Session):
        credit_user, account = credit_account

        repayment = AmountGenerator.generate_amount_credit_request_repayment()
        api_manager.user_steps.repay_credit(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        response = api_manager.user_steps.repay_credit_negative(
            create_credit_user,
            RepayRequest(creditId=credit_user.creditId, accountId=account.id, amount=repayment)
        )
        db_response = db_session.query(Account).filter_by(id=account.id).first()

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, "Негативный тест выполнился или другая ошибка"
        assert db_response is not None, "Аккаунта нет в БД"
        assert db_response.balance == account.balance, " Баланс аккаунта в БД был другой"
