from sqlalchemy import create_engine

from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL= 'sql//relacionamento.db'


engine=create_engine(DATABASE_URL , echo=False , future=True)

base = declarative_base()

Session = sessionmaker(bind=engine, future = True)

from  sqlalchemy import create_engine,column,insert,String,Float,ForeignKey
        
from  sqlalchemy import declarative_base , relationshipn , sessionmaker
