from dataclasses import dataclass
from enum import Enum
from typing import Optional, Type

from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.models.get_transactions_response import GetTransactionsResponse
from src.main.api.models.get_users_response import GetUsersResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models.repay_response import RepayResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.transfer_response import TransferResponse
from src.main.api.models.up_account_request import UpAccountRequest
from src.main.api.models.up_account_response import UpAccountResponse
from pydantic import BaseModel as PydanticBaseModel


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[PydanticBaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        url="/admin/create",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse
    )
    ADMIN_CREATE_CREDIT_USER = EndpointConfiguration(
        url="/admin/create",
        request_model=CreateUserCreditRequest,
        response_model=CreateUserResponse
    )
    ADMIN_DELETE_USER = EndpointConfiguration(
        url="/admin/users",
        request_model=None,
        response_model=None
    )
    ADMIN_GET_USERS = EndpointConfiguration(
        url="/admin/users",
        request_model=None,
        response_model=GetUsersResponse
    )
    LOGIN_USER = EndpointConfiguration(
        request_model=LoginUserRequest,
        url="/auth/token/login",
        response_model=LoginUserResponse
    )
    CREATE_ACCOUNT = EndpointConfiguration(
        request_model=None,
        url="/account/create",
        response_model=CreateBankAccountResponse
    )
    UP_ACCOUNT = EndpointConfiguration(
        request_model=UpAccountRequest,
        url="/account/deposit",
        response_model=UpAccountResponse
    )
    TRANSFER = EndpointConfiguration(
        request_model=TransferRequest,
        url="/account/transfer",
        response_model=TransferResponse
    )
    CREDIT_REQUEST = EndpointConfiguration(
        request_model=CreditRequest,
        url="/credit/request",
        response_model=CreditResponse
    )
    REPAY_REQUEST = EndpointConfiguration(
        request_model=RepayRequest,
        url="/credit/repay",
        response_model=RepayResponse
    )
    GET_TRANSACTIONS = EndpointConfiguration(
        request_model=None,
        url="/account/transactions/{id}",
        response_model=GetTransactionsResponse
    )
