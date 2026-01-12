from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


# create models per table#
class Person(Base):
    __tablename__ = "persons"
    id = Column(Integer, primary_key=True)
    user = Column(String)
    uid = Column(String, unique=True)
    managers_id = Column(String)

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True)
    app_name = Column(String)
    server_name = Column(String)
    it_custodian_ck = Column(String)

class VaultRequest(Base):
    __tablename__ = "vault_requests"
    id = Column(Integer, primary_key=True)
    uid = Column(String)
    server_name = Column(String)
    reason = Column(String)
    request_number = Column(String)
