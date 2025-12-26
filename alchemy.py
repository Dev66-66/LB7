from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)

class Post(Base):
    __tablename__ = 'posts'
    id = Column(Integer, primary_key=True)
    title = Column(String, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))

engine = create_engine('sqlite:///:memory:')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

user1 = User(name="Ivan")
session.add(user1)
session.commit()

post1 = Post(title="Post 1", user_id=user1.id)
post2 = Post(title="Post 2", user_id=user1.id)
session.add_all([post1, post2])
session.commit()

user = session.query(User).filter(User.name == "Ivan").first()
print(f"Found: {user.name}")

posts = session.query(Post).filter(Post.user_id == user.id).all()
print(f"His posts: {[p.title for p in posts]}")

session.close()