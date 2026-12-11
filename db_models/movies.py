# movies.py
from sqlalchemy import Column, String, Boolean, DateTime, Integer, Float
from sqlalchemy.orm import declarative_base
from typing import Dict, Any

Base = declarative_base()


class MovieDBModel(Base):
    __tablename__ = 'movies'

    id = Column(Integer, primary_key=True, nullable=False)  # int в БД
    name = Column(String, nullable=False)  # text в БД
    price = Column(Integer, nullable=False)  # int в БД
    description = Column(String, nullable=False)  # text в БД
    image_url = Column(String, nullable=True)  # text в БД
    location = Column(String, nullable=False)  # text в БД
    published = Column(Boolean, nullable=False)  # bool в БД
    genre_id = Column(Integer, nullable=False)  # int в БД
    created_at = Column(DateTime, nullable=False)  # timestamp в БД
    rating = Column(Float, nullable=False)  # double precision в БД

    def to_dict(self) -> Dict[str, Any]:
        """Преобразование в словарь"""
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'description': self.description,
            'image_url': self.image_url,
            'location': self.location,
            'published': self.published,
            'genre_id': self.genre_id,
            'created_at': self.created_at,
            'rating': self.rating
        }

    def __repr__(self):
        return f"<Movie(id='{self.id}', name='{self.name}')>"
