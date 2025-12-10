from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, Boolean
from app import db

# Категорії постів
post_categories = ('news', 'publication', 'tech', 'other')

class Post(db.Model):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, unique=True)
    title = Column(String(150), nullable=False)
    content = Column(Text, nullable=False)
    posted = Column(DateTime, default=datetime.utcnow, nullable=False)
    category = Column(Enum(*post_categories, name="post_category"), nullable=False, default="other")

    # Нові поля
    is_active = Column(Boolean, default=True, nullable=False)
    author = Column(String(20), default="Anonymous", nullable=False)

    def __repr__(self):
        return f"<Post id={self.id} title={self.title!r} category={self.category!r} " \
               f"is_active={self.is_active} author={self.author!r}>"
