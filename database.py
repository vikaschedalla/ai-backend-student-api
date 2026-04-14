from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

database_url = "sqlite:///./students.db"
engine = create_engine(database_url, connect_args = {"check_same_thread": False})
sessionlocal = sessionmaker(bind = engine)
base = declarative_base()