from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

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
    id_user: Mapped[int] = mapped_column(primary_key=True)

    def serialize(self):
        return {
            "id": self.id,
            "text": self.text,
            "id_user": self.id_user
            # do not serialize the password, its a security breach
        }
    

class Likes(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    id_post: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[str] = mapped_column(nullable=False)
    id_user: Mapped[int] = mapped_column(primary_key=True)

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
    id_post: Mapped[int] = mapped_column(primary_key=True)
    id_user: Mapped[int] = mapped_column(primary_key=True)
    comment: Mapped[str] = mapped_column(nullable=False)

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
    id_follow: Mapped[int] = mapped_column(primary_key=True)
    id_followed: Mapped[int] = mapped_column(primary_key=True)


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
    user_id: Mapped[int] = mapped_column(primary_key=True)


    def serialize(self):
        return {
            "id": self.id,
            "music": self.music,
            "url": self.url,
            "id_user_id": self.user_id
            # do not serialize the password, its a security breach
        }


class Messages(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[int] = mapped_column(primary_key=True)
    only_followers: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    message: Mapped[str] = mapped_column(nullable=False)
    to_user_id: Mapped[int] = mapped_column(primary_key=True)
    from_user_id: Mapped[int] = mapped_column(primary_key=True)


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
    id_user: Mapped[int] = mapped_column(primary_key=True)
    save_live: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    url: Mapped[str] = mapped_column(nullable=False)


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