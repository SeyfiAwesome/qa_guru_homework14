from dataclasses import dataclass


@dataclass
class User:
    name: str
    phone: str
    email: str


valid_user = User(
    name="Artur",
    phone="+79217392590",
    email="arturoleynik@yandex.ru"
)

invalid_name_user = User(
    name="",
    phone="+79217392590",
    email="arturoleynik@yandex.ru"
)

invalid_phone_user = User(
    name="Artur",
    phone="+7921",
    email="arturoleynik@yandex.ru"
)