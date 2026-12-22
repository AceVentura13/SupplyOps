from sqlalchemy.orm import DeclarativeBase
from dotenv import load_dotenv

load_dotenv()

import os

class Base(DeclarativeBase):
   pass