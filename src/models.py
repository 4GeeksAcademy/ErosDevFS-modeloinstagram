from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

db = SQLAlchemy()

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)


    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }

class Users(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    post: Mapped[List["Post"]] = relationship(back_populates="users")
    likes: Mapped[List["Likes"]] = relationship(back_populates="users")
    comments: Mapped[List["Comments"]] = relationship(back_populates="users")
    stories: Mapped[List["Stories"]] = relationship(back_populates="users")
    lives: Mapped[List["Lives"]] = relationship(back_populates="users")
    messages: Mapped[List["Messages"]] = relationship(back_populates="users")
    followers: Mapped[List["Followers"]] = relationship(back_populates="users")


    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            # do not serialize the password, its a security breach
        }



class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    url: Mapped[str] = mapped_column(nullable=False)
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    comments: Mapped[List["Comments"]] = relationship(back_populates="post")
    likes: Mapped[List["Likes"]] = relationship(back_populates="post")

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="post")

    def serialize(self):
        return {
            "id": self.id,
            "text": self.text,
            "id_user": self.id_user
            # do not serialize the password, its a security breach
        }
    

class Likes(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    id_post: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)
    date: Mapped[str] = mapped_column(nullable=False)
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="likes")

    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Post"] = relationship(back_populates="likes")

    def serialize(self):
        return {
            "id": self.id,
            "date": self.date,
            "id_user": self.id_user,
            "id_post": self.id_post
            # do not serialize the password, its a security breach
        }


class Comments(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    id_post: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    comment: Mapped[str] = mapped_column(nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="comments")

    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Post"] = relationship(back_populates="comments")

    def serialize(self):
        return {
            "id": self.id,
            "id_user": self.id_user,
            "id_post": self.id_post,
            "comment": self.comment
            # do not serialize the password, its a security breach
        }


class Followers(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    id_follow: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    id_followed: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="followers")    

    def serialize(self):
        return {
            "id": self.id,
            "id_follow": self.id_follow,
            "id_followed": self.id_followed
            # do not serialize the password, its a security breach
        }
    
    
class Stories(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    music: Mapped[str] = mapped_column(nullable=False)
    url: Mapped[str] = mapped_column(nullable=False)
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="stories")

    def serialize(self):
        return {
            "id": self.id,
            "music": self.music,
            "url": self.url,
            "id_user": self.id_user
            # do not serialize the password, its a security breach
        }


class Messages(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[int] = mapped_column(nullable=False)
    only_followers: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    message: Mapped[str] = mapped_column(nullable=False)
    to_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    from_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="messages")

    def serialize(self):
        return {
            "id": self.id,
            "chat_id": self.chat_id,
            "only_followers": self.only_followers,
            "message": self.message,
            "to_user_id": self.to_user_id,
            "from_user_id": self.from_user_id
            # do not serialize the password, its a security breach
        }

class Lives(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(nullable=False)
    date: Mapped[str] = mapped_column(nullable=False)
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    save_live: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    url: Mapped[str] = mapped_column(nullable=False)

    users_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    users: Mapped["Users"] = relationship(back_populates="lives")

    def serialize(self):
        return {
            "id": self.id,
            "text": self.text,
            "date": self.date,
            "id_user": self.id_user,
            "save_live": self.save_live,
            "url": self.url
            # do not serialize the password, its a security breach
        }