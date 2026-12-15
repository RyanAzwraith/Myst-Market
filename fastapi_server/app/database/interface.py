from abc import ABC, abstractmethod
from typing import Generator
from sqlalchemy.orm import Session

from .media import Media
from .order import Order
from .item import Item
from .payment import Payment
from .product import Product
from .review import Review
from .sale import Sale
from .user import User

class Database(ABC):

    @abstractmethod
    def session_factory(self) -> Generator[Session, None, None]:
        ...

    @abstractmethod
    def with_session(self, session: Session) -> "Database":
        ...

    @property
    @abstractmethod
    def media(self) -> Media:
        ...

    @property
    @abstractmethod
    def order(self) -> Order:
        ...

    @property
    @abstractmethod
    def item(self) -> Item:
        ...

    @property
    @abstractmethod
    def payment(self) -> Payment:
        ...

    @property
    @abstractmethod
    def product(self) -> Product:
        ...

    @property
    @abstractmethod
    def review(self) -> Review:
        ...

    @property
    @abstractmethod
    def sale(self) -> Sale:
        ...

    @property
    @abstractmethod
    def user(self) -> User:
        ...


__all__ = [
    "Database",
    "Media",
    "Order",
    "Item",
    "Payment",
    "Product",
    "Review",
    "Sale",
    "User",
]
