"""
Docstring for app.models.base
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Base class for ORM classes.
    """

    # Limit the represented columns in print by number and name
    repr_cols_num = 3
    repr_cols = tuple()

    def __repr__(self):
        """
        Relationships shouldn't be used in repr! It can force extra dowload from DB.
        """
        cols = []
        for idx, col in enumerate(self.__table__.columns.keys()):
            if col in self.repr_cols or idx < self.repr_cols_num:
                cols.append(f"{col}={getattr(self, col)}")
        return f"<{self.__class__.__name__} {','.join(cols)}>"
