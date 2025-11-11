"""
Visitor Pattern - Element interface
"""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from visitor import DessertVisitor


class DessertElement(ABC):
    """Element that can be visited"""
    
    @abstractmethod
    def accept(self, visitor: 'DessertVisitor') -> None:
        """Accept visitor"""
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """Get dessert name"""
        pass


class Cake(DessertElement):
    """Concrete Element - Cake"""
    
    def __init__(self, name: str, base_price: float, weight: float):
        self._name = name
        self._base_price = base_price
        self._weight = weight  # in kg
        self._has_nuts = False
        self._has_gluten = True
    
    def accept(self, visitor: 'DessertVisitor') -> None:
        visitor.visit_cake(self)
    
    def get_name(self) -> str:
        return self._name
    
    @property
    def base_price(self) -> float:
        return self._base_price
    
    @property
    def weight(self) -> float:
        return self._weight
    
    @property
    def has_nuts(self) -> bool:
        return self._has_nuts
    
    @property
    def has_gluten(self) -> bool:
        return self._has_gluten
    
    def set_has_nuts(self, value: bool) -> None:
        self._has_nuts = value


class Cookie(DessertElement):
    """Concrete Element - Cookie"""
    
    def __init__(self, name: str, base_price: float, quantity: int):
        self._name = name
        self._base_price = base_price
        self._quantity = quantity
        self._has_nuts = True
        self._has_gluten = True
    
    def accept(self, visitor: 'DessertVisitor') -> None:
        visitor.visit_cookie(self)
    
    def get_name(self) -> str:
        return self._name
    
    @property
    def base_price(self) -> float:
        return self._base_price
    
    @property
    def quantity(self) -> int:
        return self._quantity
    
    @property
    def has_nuts(self) -> bool:
        return self._has_nuts
    
    @property
    def has_gluten(self) -> bool:
        return self._has_gluten


class Pastry(DessertElement):
    """Concrete Element - Pastry"""
    
    def __init__(self, name: str, base_price: float, pieces: int):
        self._name = name
        self._base_price = base_price
        self._pieces = pieces
        self._has_nuts = False
        self._has_gluten = True
    
    def accept(self, visitor: 'DessertVisitor') -> None:
        visitor.visit_pastry(self)
    
    def get_name(self) -> str:
        return self._name
    
    @property
    def base_price(self) -> float:
        return self._base_price
    
    @property
    def pieces(self) -> int:
        return self._pieces
    
    @property
    def has_nuts(self) -> bool:
        return self._has_nuts
    
    @property
    def has_gluten(self) -> bool:
        return self._has_gluten
