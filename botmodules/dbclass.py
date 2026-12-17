from sqlalchemy import Column, Integer, String, SmallInteger, Text, CHAR, Date, Time, Boolean, Float
from sqlalchemy.orm import  DeclarativeBase,  relationship
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
# from settings import *
import uuid
import datetime
TABLE_PREFIX = 'botui_'
class Base(DeclarativeBase):
    pass

class Url(Base):
    __tablename__ =  TABLE_PREFIX + "url"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    link: Mapped[str] = mapped_column(String(255))
    mentionto: Mapped[str] = mapped_column(String(255))

class Setting(Base):
    __tablename__ =  TABLE_PREFIX + "setting"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    key: Mapped[str] = mapped_column(String(255))
    value: Mapped[str] = mapped_column(Text)
