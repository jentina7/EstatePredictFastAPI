from enum import Enum as PyEnum
from datetime import datetime, date
from typing import Optional, List
from sqlalchemy import Integer, String, Text, SmallInteger, Enum, DateTime, ForeignKey, Date, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .db import Base


class RoleChoices(str, PyEnum):
    admin = 'Admin'
    seller = 'Seller'
    buyer = 'Buyer'


class PreferredLanguage(str, PyEnum):
    kg = 'KG'
    ru = 'RU'
    en = 'EN'


class ConditionChoices(str, PyEnum):
    new = 'New'
    used = 'Used'


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.buyer)
    preferred_language: Mapped[PreferredLanguage] = mapped_column(Enum(PreferredLanguage), default=PreferredLanguage.ru)
    password: Mapped[str] = mapped_column(String)
    date_registered: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    seller: Mapped[List['Property']] = relationship(back_populates='property_seller', cascade='all, delete-orphan')
    author_review: Mapped[List['Review']] = relationship(foreign_keys='Review.author_id', back_populates='author', cascade='all, delete-orphan')
    seller_review: Mapped[List['Review']] = relationship(foreign_keys='Review.seller_id', back_populates='seller_review', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.username}, {self.first_name}'


class Region(Base):
    __tablename__ = 'region'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name: Mapped[str] = mapped_column(String(32), unique=True)

    city: Mapped[List['City']] = relationship(back_populates='region', cascade='all, delete-orphan')
    region_property: Mapped[List['Property']] = relationship(back_populates='region_prop', cascade='all, delete-orphan')

    def __str__(self):
        return self.region_name


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(64), unique=True)
    region_id: Mapped[int] = mapped_column(ForeignKey('region.id'))

    region: Mapped['Region'] = relationship(back_populates='city')
    property_city: Mapped[List['Property']] = relationship(back_populates='city_prop', cascade='all, delete-orphan')

    def __str__(self):
        return self.city_name


class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text)
    property_type: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(300), unique=True)
    area: Mapped[str] = mapped_column(String(50))
    district: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer, default=0)
    rooms: Mapped[int] = mapped_column(SmallInteger, default=0)
    floor: Mapped[int] = mapped_column(SmallInteger, default=0)
    total_floors: Mapped[Optional[int]] = mapped_column(SmallInteger, default=1, nullable=True)
    documents: Mapped[bool] = mapped_column(Boolean, default=True)
    condition_choices: Mapped[ConditionChoices] = mapped_column(Enum(ConditionChoices), default=ConditionChoices.new)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    region_id: Mapped[int] = mapped_column(ForeignKey('region.id'))
    region_prop: Mapped['Region'] = relationship(back_populates='region_property')
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city_prop: Mapped['City'] = relationship(back_populates='property_city')
    seller_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    property_seller: Mapped['UserProfile'] = relationship(back_populates='seller')
    images: Mapped[List['Images']] = relationship(back_populates='property_images', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.region_prop.region_name} - {self.rooms} - {self.price}'


class Images(Base):
    __tablename__ = 'images'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    images: Mapped[str] = mapped_column(String)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))

    property_images: Mapped['Property'] = relationship(back_populates='images')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    text: Mapped[str] = mapped_column(Text)
    stars: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    author_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    author: Mapped['UserProfile'] = relationship(foreign_keys=[author_id], back_populates='author_review')

    seller_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    seller_review: Mapped['UserProfile'] = relationship(foreign_keys=[seller_id], back_populates='seller_review')

    def __str__(self):
        return f'{self.author.username} - {self.seller_review.username}'