"""
Visitor Pattern - Visitor interface and concrete visitors
"""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from dessert import Cake, Cookie, Pastry


class DessertVisitor(ABC):
    """Visitor interface"""
    
    @abstractmethod
    def visit_cake(self, cake: 'Cake') -> None:
        """Visit cake"""
        pass
    
    @abstractmethod
    def visit_cookie(self, cookie: 'Cookie') -> None:
        """Visit cookie"""
        pass
    
    @abstractmethod
    def visit_pastry(self, pastry: 'Pastry') -> None:
        """Visit pastry"""
        pass


class PriceCalculatorVisitor(DessertVisitor):
    """Concrete Visitor - Calculate total price"""
    
    def __init__(self):
        self.total_price = 0.0
    
    def visit_cake(self, cake: 'Cake') -> None:
        # Price calculation: base price + weight surcharge
        price = cake.base_price + (cake.weight * 100)
        self.total_price += price
        print(f"  {cake.get_name()} (Cake): ${price:.2f}")
    
    def visit_cookie(self, cookie: 'Cookie') -> None:
        # Price calculation: base price * quantity
        price = cookie.base_price * cookie.quantity
        self.total_price += price
        print(f"  {cookie.get_name()} (Cookie pack): ${price:.2f}")
    
    def visit_pastry(self, pastry: 'Pastry') -> None:
        # Price calculation: base price * pieces
        price = pastry.base_price * pastry.pieces
        self.total_price += price
        print(f"  {pastry.get_name()} (Pastry): ${price:.2f}")
    
    def get_total(self) -> float:
        return self.total_price


class NutritionCalculatorVisitor(DessertVisitor):
    """Concrete Visitor - Calculate nutrition info"""
    
    def __init__(self):
        self.total_calories = 0
    
    def visit_cake(self, cake: 'Cake') -> None:
        # Approximate: 350 calories per 100g
        calories = int(cake.weight * 1000 * 3.5)
        self.total_calories += calories
        print(f"  {cake.get_name()}: ~{calories} calories")
    
    def visit_cookie(self, cookie: 'Cookie') -> None:
        # Approximate: 50 calories per cookie
        calories = cookie.quantity * 50
        self.total_calories += calories
        print(f"  {cookie.get_name()}: ~{calories} calories")
    
    def visit_pastry(self, pastry: 'Pastry') -> None:
        # Approximate: 200 calories per piece
        calories = pastry.pieces * 200
        self.total_calories += calories
        print(f"  {pastry.get_name()}: ~{calories} calories")
    
    def get_total(self) -> int:
        return self.total_calories


class AllergenCheckerVisitor(DessertVisitor):
    """Concrete Visitor - Check for allergens"""
    
    def __init__(self):
        self.has_nuts_items = []
        self.has_gluten_items = []
    
    def visit_cake(self, cake: 'Cake') -> None:
        if cake.has_nuts:
            self.has_nuts_items.append(cake.get_name())
        if cake.has_gluten:
            self.has_gluten_items.append(cake.get_name())
    
    def visit_cookie(self, cookie: 'Cookie') -> None:
        if cookie.has_nuts:
            self.has_nuts_items.append(cookie.get_name())
        if cookie.has_gluten:
            self.has_gluten_items.append(cookie.get_name())
    
    def visit_pastry(self, pastry: 'Pastry') -> None:
        if pastry.has_nuts:
            self.has_nuts_items.append(pastry.get_name())
        if pastry.has_gluten:
            self.has_gluten_items.append(pastry.get_name())
    
    def print_report(self) -> None:
        print("\n⚠️  Allergen Report:")
        if self.has_nuts_items:
            print(f"  Contains NUTS: {', '.join(self.has_nuts_items)}")
        else:
            print("  ✓ No nuts detected")
        
        if self.has_gluten_items:
            print(f"  Contains GLUTEN: {', '.join(self.has_gluten_items)}")
        else:
            print("  ✓ No gluten detected")


class DiscountVisitor(DessertVisitor):
    """Concrete Visitor - Apply discounts"""
    
    def __init__(self, discount_percent: float):
        self.discount_percent = discount_percent
        self.total_saved = 0.0
    
    def visit_cake(self, cake: 'Cake') -> None:
        original_price = cake.base_price + (cake.weight * 100)
        discount = original_price * (self.discount_percent / 100)
        self.total_saved += discount
        print(f"  {cake.get_name()}: ${discount:.2f} discount")
    
    def visit_cookie(self, cookie: 'Cookie') -> None:
        original_price = cookie.base_price * cookie.quantity
        discount = original_price * (self.discount_percent / 100)
        self.total_saved += discount
        print(f"  {cookie.get_name()}: ${discount:.2f} discount")
    
    def visit_pastry(self, pastry: 'Pastry') -> None:
        original_price = pastry.base_price * pastry.pieces
        discount = original_price * (self.discount_percent / 100)
        self.total_saved += discount
        print(f"  {pastry.get_name()}: ${discount:.2f} discount")
    
    def get_total_saved(self) -> float:
        return self.total_saved
