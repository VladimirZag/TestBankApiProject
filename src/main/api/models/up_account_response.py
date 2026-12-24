from src.main.api.models.base_model import BaseModel


class UpAccountResponse(BaseModel):
    id: int
    balance: int