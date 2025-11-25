from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///data.db", echo=False)
Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)


# Test

Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()

new_user = User(name="Azizbek")
session.add(new_user)
session.commit()
#
# users = session.query(User).all()
#
# for i in users:
# print(i.name)
#
# user = session.query(User).filter_by(name="Azizbek").first()

# session.delete(user)
# session.commit()
