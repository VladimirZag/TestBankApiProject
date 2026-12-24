from typing import List, Any

from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models import create_user_credit_request
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.login_user_response import User
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.up_account_request import UpAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        self.created_obj.append(response)
        return response

    def up_account(self, create_user_request: CreateUserRequest, up_account_request: UpAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.UP_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(up_account_request)
        return response

    def up_account_negative(self, create_user_request: CreateUserRequest, up_account_request: UpAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.UP_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(up_account_request)
        return response

    def transfer(self, create_user_request: CreateUserRequest, transfer_request: TransferRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_negative(self, create_user_request: CreateUserRequest, transfer_request: TransferRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_bad()
        ).post(transfer_request)
        return response

    def create_credit_account(self, create_credit_user_request: CreateUserCreditRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_credit_user_request.username,
                                      password=create_credit_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        self.created_obj.append(response)
        return response

    def credit_request(self, create_user_credit_request: CreateUserCreditRequest, credit_request: CreditRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def credit_request_negative(self, create_user_request: CreateUserRequest, credit_request: CreditRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_forbidden()
        ).post(credit_request)
        return response

    def repay_credit(self, create_user_credit_request: CreateUserCreditRequest, repay_request: RepayRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.REPAY_REQUEST,
            ResponseSpecs.request_ok()
        ).post(repay_request)
        return response

    def repay_credit_negative(self, create_user_credit_request: CreateUserCreditRequest, repay_request: RepayRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.REPAY_REQUEST,
            ResponseSpecs.request_wrong()
        ).post(repay_request)
        return response

    def get_transactions(self, create_user_request: CreateUserRequest, account_id: int):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.GET_TRANSACTIONS,
            ResponseSpecs.request_ok()
        ).get(id=account_id)
        return response
