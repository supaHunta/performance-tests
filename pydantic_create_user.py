import time

from pydantic import BaseModel, EmailStr, Field, ConfigDict
from pydantic.alias_generators import to_camel


class UserSchema(BaseModel):
    """
    Схема, содержащая в себе данные о пользователе
    """

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    id: str
    email: EmailStr
    last_name: str
    first_name: str
    middle_name: str
    phone_number: str


class CreateUserSchema(BaseModel):
    """
    Схема запроса на создание пользователя
    """

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    email: EmailStr = Field(default=f"test{time.time()}@gmail.com")
    last_name: str = Field(default="Smith")
    middle_name: str = Field(default="Adam")
    first_name: str = Field(default="John")
    phone_number: str = Field(default="+79999999999")

class CreateUserResponseSchema(BaseModel):
    """
    Схема ответа на запрос создания пользователя
    """

    user: UserSchema


