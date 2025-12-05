from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    concrete_name: str
    concrete_surname: str
    concrete_email: str
    concrete_gender: str
    concrete_phone: str
    concrete_birth_day: str
    concrete_birth_month: str
    concrete_birth_year: str
    concrete_subject: str
    concrete_hobby: str
    picture_folder: str
    picture_file: str
    concrete_address: str
    concrete_state: str
    concrete_city: str