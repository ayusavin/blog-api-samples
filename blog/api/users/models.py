from abc import ABC, abstractmethod
from typing import Any, TypeVar, Generic

from blog.api.users.schemas import PublicCreateUser, Session, User

T = TypeVar('T')


class Model(ABC, Generic[T]):
    @abstractmethod
    def create(self, user: T) -> T:
        pass

    @abstractmethod
    def get(self, id: str) -> T:
        pass

    @abstractmethod
    def update(self, id: str, user: T) -> T:
        pass

    @abstractmethod
    def delete(self, id: str) -> T:
        pass

    @abstractmethod
    def list(self, filter: dict[str, Any] = {}) -> list[T]:
        pass

class DictModel(Model[T]):
    def __init__(self, data: dict[str, T] = {}):
        self.data = data

    def create(self, user: T) -> T:
        self.data[user.id] = user
        return user

    def get(self, id: str) -> T:
        return self.data[id]
    
    def update(self, id: str, user: T) -> T:
        self.data[id] = user
        return user
    
    def delete(self, id: str) -> T:
        return self.data.pop(id)
    
    def list(self, filter: dict[str, Any] = {}) -> list[T]:
        return [user for user in self.data.values() if all(getattr(user, key) == value for key, value in filter.items())]

class UserModel(DictModel[User]):
    pass

class SessionModel(DictModel[Session]):
    pass
