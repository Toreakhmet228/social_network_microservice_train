from sqlalchemy import Column, Integer, String, Boolean, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from db import Base

# Таблица связи для друзей (many-to-many self-referential)
friends_table = Table(
    'friends',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('friend_id', Integer, ForeignKey('users.id'))
)

followers_table = Table(
    'followers',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('follower_id', Integer, ForeignKey('users.id'))
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=True)
    active = Column(Boolean, default=False)
    confirm_token = Column(String, nullable=True)
    confirmed_at = Column(DateTime, nullable=True)
    image = Column(String, nullable=True)
    confirm_number = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 🤝 Друзья
    friends = relationship(
        "User",
        secondary=friends_table,
        primaryjoin=id==friends_table.c.user_id,
        secondaryjoin=id==friends_table.c.friend_id,
        backref="friend_of"
    )

    # 👥 Подписчики и на кого подписан
    followers = relationship(
        "User",
        secondary=followers_table,
        primaryjoin=id==followers_table.c.user_id,
        secondaryjoin=id==followers_table.c.follower_id,
        backref="following"
    )
from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from db import Base

class FriendRequest(Base):
    __tablename__ = "friend_requests"

    id = Column(Integer, primary_key=True)
    from_user_id = Column(Integer, ForeignKey("users.id"))
    to_user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  # pending / accepted / rejected
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    from_user = relationship("User", foreign_keys=[from_user_id])
    to_user = relationship("User", foreign_keys=[to_user_id])
