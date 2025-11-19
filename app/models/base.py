from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

Base = declarative_base()


def get_engine():
    database_url = os.getenv('DATABASE_URL', 'postgresql://demo_user:demo_password@localhost:5432/demo_db')
    return create_engine(database_url, echo=True)


def get_session():
    engine = get_engine()
    Session = sessionmaker(bind=engine)
    return Session()


def init_db():
    engine = get_engine()
    # デモなのでテーブル全消しから作り直す
    print("Dropping all existing tables...")
    Base.metadata.drop_all(engine)
    print("Creating all tables...")
    Base.metadata.create_all(engine)
    print("Database tables created successfully!")
