import logging
from typing import List, Any

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.db.engine import Session as SessionFactory
from src.main.api.db.models.credit_table import Credit
from src.main.api.db.models.transaction_table import Transaction
from src.main.api.models.create_bank_account_response import CreateBankAccountResponse
from src.main.api.models.create_user_response import CreateUserResponse


# @pytest.fixture
# def created_obj():
#     objects: List[Any] = []
#     yield objects
#     clean_test_data(objects)
#
#
# def clean_test_data(objects: List[Any]):
#     api_manager = ApiManager(objects)
#     for obj in reversed(objects):
#         if isinstance(obj, CreateUserResponse):
#             api_manager.admin_steps.delete_user(obj.id)
#         else:
#             logging.warning(f"Error in delete user_id: {obj.id}")

@pytest.fixture
def created_obj():
    objects: List[Any] = []
    yield objects
    with SessionFactory() as cleanup_session:
        clean_test_data(objects, cleanup_session)


# def clean_test_data(objects: List[Any], db_session: Session):
#     for obj in reversed(objects):
#         if isinstance(obj, CreateBankAccountResponse):
#             AccountCrudDb.delete_account_by_id(account_id=obj.id, db=db_session)
#         elif not isinstance(obj, CreateUserResponse):
#             logging.warning(f"Error in delete user_id: {obj.id}")
#
#     api_manager = ApiManager(objects)
#     for obj in reversed(objects):
#         if isinstance(obj, CreateUserResponse):
#             api_manager.admin_steps.delete_user(obj.id)

def clean_test_data(objects: List[Any], db_session: Session):
    account_ids = [o.id for o in objects if isinstance(o, CreateBankAccountResponse)]
    user_ids = [o.id for o in objects if isinstance(o, CreateUserResponse)]

    if account_ids:
        db_session.query(Transaction).filter(
            (Transaction.to_account_id.in_(account_ids))
            | (Transaction.from_account_id.in_(account_ids))
        ).delete(synchronize_session=False)

    if account_ids:
        credit_ids = [
            row[0] for row in db_session.query(Credit.id)
            .filter(Credit.account_id.in_(account_ids)).all()
        ]
        if credit_ids:
            db_session.query(Transaction).filter(
                Transaction.credit_id.in_(credit_ids)
            ).delete(synchronize_session=False)

    db_session.flush()

    if account_ids:
        db_session.query(Credit).filter(
            Credit.account_id.in_(account_ids)
        ).delete(synchronize_session=False)
    db_session.flush()

    for acc_id in reversed(account_ids):
        AccountCrudDb.delete_account_by_id(account_id=acc_id, db=db_session)

    api_manager = ApiManager(objects)
    for user_id in reversed(user_ids):
        api_manager.admin_steps.delete_user(user_id)

    for obj in objects:
        if not isinstance(obj, (CreateBankAccountResponse, CreateUserResponse)):
            logging.warning(f"Unknown object in cleanup: {type(obj)}")
