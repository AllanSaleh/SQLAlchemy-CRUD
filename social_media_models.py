from sqlalchemy import create_engine, Integer, String, Float, ForeignKey, DateTime, Table, Column
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column, relationship
from datetime import datetime

Base = declarative_base()

engine = create_engine('sqlite:///socials.db')

following = Table(
  'following',
  Base.metadata,
  Column('follower_id', Integer, ForeignKey('users.id')),
  Column('followed_id', Integer, ForeignKey('users.id'))
)

likes = Table(
  "likes",
  Base.metadata,
  Column('users_id', Integer, ForeignKey('users.id')),
  Column('posts_id', Integer, ForeignKey('posts.id'))
)

class Users(Base):
  __tablename__ = 'users'

  id: Mapped[int] = mapped_column(primary_key=True)
  username: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
  bio: Mapped[str] = mapped_column(String(40), nullable=False)
  created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), nullable=False)

  user_posts: Mapped[list['Posts']] = relationship('Posts', back_populates='user')
  liked_posts: Mapped[list['Posts']] = relationship('Posts', secondary=likes, back_populates='liked_by')

  following: Mapped[list['Users']] = relationship(
    'Users',
    secondary="following",
    primaryjoin="Users.id==following.c.follower_id",
    secondaryjoin="Users.id==following.c.followed_id",
    backref='followed_by'
  )

class Posts(Base):
  __tablename__ = "posts"

  id: Mapped[int] = mapped_column(primary_key=True)
  img: Mapped[str] = mapped_column(String(500), nullable=False)
  caption: Mapped[str] = mapped_column(String(500))
  location: Mapped[float] = mapped_column(Float, nullable=True)
  user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))

  user: Mapped['Users'] = relationship('Users', back_populates='user_posts')
  liked_by: Mapped[list['Users']] = relationship('Users', secondary=likes, back_populates='liked_posts')

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


# -------------------- Creating Data ---------------------------

# create a database session
Session = sessionmaker(engine) # Create a Session class
session = Session() #Creating an instance of the Session class

# Create a user and add them to the db
new_user = Users(username="allan", bio="just a guy")
session.add(new_user)
session.commit()

# Create a new_post for the user in my db
new_post = Posts(img="https://images.unsplash.com/photo-1762304608351-84ae7b48fe5e?ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&q=80&w=686", caption="What a beautiful view!", user=new_user)

session.add(new_post)
session.commit()

new_users = [
  Users(username='Bart_Simpson', bio="Don't have a cow, man"),
  Users(username="bob", bio="Bob is the bomb . com"),
  Users(username="nagelbagel", bio="i'm just a gorl"),
  Users(username="BigPapa", bio="just a guy"),
  Users(username="Chill Guy", bio="Learning to learn"),
  Users(username='edi', bio="always hungry"),
  Users(username="Dark Lord", bio = "aspiring to dominate"),
  Users(username = 'Jaz', bio = 'there is cat hair on my face')
]

# Adding a list of user objects to the session
session.add_all(new_users)
session.commit()

# ----------------------- Reading Data ---------------------------

# Getting all items from a table
# Syntax
# items = session.query(ModelClass).all()

def show_users():
  all_users = session.query(Users).all() #SQL Query: SELECT * FROM users;
  print(all_users)

  print('--------------- My Users ------------------')
  for user in all_users:
    print(f"{user.id}.) {user.username}: {user.bio}")

show_users()


# Getting specific item from a table

print("Getting user with number: 5")
big_popa = session.get(Users, 5) #Can only use .get when querying a PK
print(big_popa.username)


def user_by_name(username):
  user = session.query(Users).where(Users.username == username).first() #.first() returns the first match to the query

  # print(user.username, user.bio)
  return user

edi = user_by_name("edi")

print(edi.username)


allan = user_by_name("allan")

for post in allan.user_posts: #calling relationship attributes posts that returns a list of Post objects then loops through them
  print(post.caption)

# -------------------------- UPDATING DATA ------------------

# Pull the user out
user_to_update = session.query(Users).where(Users.id == 1).first()
print(user_to_update)

# Reassign a field to the updated value
# change username
user_to_update.username = 'Allan A.'
session.commit() #commit the changes to the db

# ============= Delete Data ====================

# Pull the user out
user_to_delete = session.query(Users).where(Users.id == 2).first()

# delete the user
session.delete(user_to_delete)
session.commit()

allan = session.get(Users, 1)
bob = session.get(Users, 3)

print(bob.username, allan.username)

# allan follows bob
allan.following.append(bob)
session.commit()