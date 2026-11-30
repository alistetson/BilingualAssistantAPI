import os
from typing import Annotated
from fastapi import Depends
from dotenv import load_dotenv
from psycopg.rows import dict_row

from sqlmodel  import Session,create_engine


load_dotenv()
engine = create_engine(os.environ['DATABASE_URL'],echo=True)


def get_session():
        with Session(engine) as session:
            yield session

SessionDep = Annotated[Session,Depends(get_session)]