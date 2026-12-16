from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
# from sqlalchemy.ext.declarative import declarative_base

# ----
# 1. Yönetem:
# URL_DATABASE = 'postgresql+psycopg2://postgres:1234tyo@localhost:5432/QuizApplication'

# 2. Yöntem:
# URL_DATABASE = (
#     "postgresql+psycopg2://"
#     "postgres:1234tyo"
#     "@localhost:5432/QuizApplication"
# )

# 3. Yöntem:
# from sqlalchemy import URL, create_engine
# 
# URL_DATABASE = URL.create(
#     drivername="postgresql+psycopg2",
#     username="postgres",
#     password="1234tyo",
#     host="localhost",
#     port=5432,
#     database="QuizApplication",
# )


# 4. Yöntem:
import os
from dotenv import load_dotenv

load_dotenv()
URL_DATABASE = os.environ["URL_DATABASE"]

# ---

engine = create_engine(URL_DATABASE)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Test:
# try:
#     with engine.connect() as connection:
#         result = connection.execute(text("SELECT version()"))
#         print("PostgreSQL bağlantısı başarılı!")
#         print(result.scalar())
# except Exception as e:
#     print("Bağlantı hatası:", e)
# finally:
#     engine.dispose()
