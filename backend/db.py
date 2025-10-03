import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

AUTH_URL = os.getenv("AUTH_DATABASE_URL")
DATA_URL = os.getenv("DATA_DATABASE_URL")
CLOUD_SQL_CONNECTION_NAME = os.getenv("CLOUD_SQL_CONNECTION_NAME")  # project:region:instance
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
AUTH_DB_NAME = os.getenv("AUTH_DB_NAME", "authdb")
DATA_DB_NAME = os.getenv("DATA_DB_NAME", "datadb")

def _cloudsql_engine(db_name: str):
    # Cloud SQL Python Connector (pg8000)
    from google.cloud.sql.connector import Connector
    import sqlalchemy
    connector = Connector()
    def getconn():
        conn = connector.connect(
            CLOUD_SQL_CONNECTION_NAME,
            "pg8000",
            user=DB_USER,
            password=DB_PASS,
            db=db_name,
        )
        return conn
    engine = sqlalchemy.create_engine(
        "postgresql+pg8000://",
        creator=getconn,
        pool_pre_ping=True,
    )
    return engine

# Select mode: Cloud SQL connector OR plain URLs
if CLOUD_SQL_CONNECTION_NAME and DB_USER and DB_PASS:
    auth_engine = _cloudsql_engine(AUTH_DB_NAME)
    data_engine = _cloudsql_engine(DATA_DB_NAME)
else:
    if not AUTH_URL or not DATA_URL:
        raise RuntimeError("Missing AUTH_DATABASE_URL/DATA_DATABASE_URL or Cloud SQL variables")
    auth_engine = create_engine(AUTH_URL, pool_pre_ping=True)
    data_engine = create_engine(DATA_URL, pool_pre_ping=True)

SessionAuth = sessionmaker(bind=auth_engine, autoflush=False, autocommit=False)
SessionData = sessionmaker(bind=data_engine, autoflush=False, autocommit=False)
