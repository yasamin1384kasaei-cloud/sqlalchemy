from sqlalchemy import create_engine , Column, INTEGER, String , Float
from sqlalchemy.orm import declarative_base, session, sessionmaker


engine = create_engine('sqlite:///Movies_IMDB.db', echo=False)
engine.connect()

Base = declarative_base()

class movie_info(Base):
    __tablename__ = 'movie_info'
    id = Column(INTEGER, primary_key=True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)

class actor_info(Base):
    __tablename__ = 'actor_info2'
    id = Column(INTEGER, primary_key=True)
    full_name = Column(String, nullable=False)
    age = Column(INTEGER)
    awards = Column(String)
#############################################
Base.metadata.create_all(engine)
#############################################
st = sessionmaker(bind=engine)
sessionLocal = st()

# obj = movie_info(title = 'fight club', country = 'USA', rate = 8.9)
# sessionLocal.add(obj)
# sessionLocal.commit()

#obj2 = actor_info(full_name = 'Jim Carry', age = 70, awards = '3 oscars')
#sessionLocal.add(obj2)
#sessionLocal.commit()

# movie_obj = sessionLocal.query(movie_info).filter_by(title = 'inception').all()
# print(movie_obj)
# print('-' * 30)
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)

# movie_obj = sessionLocal.query(movie_info).filter_by(country = 'USA').all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.title.like('I%')).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter_by(title = 'inception').first()
# if movie_obj != None:
#     movie_obj.rate = 8.0
#     movie_obj.country = 'IRI'
#     sessionLocal.commit()

# movie_obj = sessionLocal.query(movie_info).filter_by(title = 'inception').first()
# if movie_obj != None:
#     sessionLocal.delete(movie_obj)
#     sessionLocal.commit()