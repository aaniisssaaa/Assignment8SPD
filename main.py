"""
Main module - Visitor Pattern demonstration
"""
from dessert import Cake, Cookie, Pastry, DessertElement
from visitor import (
    PriceCalculatorVisitor,
    NutritionCalculatorVisitor,
    AllergenCheckerVisitor,
    DiscountVisitor
)
from typing import List


def print_header(title: str) -> None:
    """Print section header"""
    print(f"\n{'=' * 60}")
    print(f" {title}")
    print('=' * 60)


def main():
    """Main function demonstrating Visitor Pattern"""
    
    print_header("CONFECTIONERY MANAGEMENT SYSTEM - VISITOR PATTERN")
    
    # Create dessert collection
    desserts: List[DessertElement] = [
        Cake("Chocolate Cake", 500.0, 1.5),  # 1.5 kg cake
        Cookie("Oatmeal Cookies", 3.0, 12),  # 12 cookies
        Pastry("Croissant", 4.0, 6),  # 6 pieces
        Cake("Napoleon", 600.0, 1.0),  # 1 kg cake
        Cookie("Chocolate Chip", 3.5, 10),  # 10 cookies
    ]
    
    # Mark one cake as containing nuts
    if isinstance(desserts[0], Cake):
        desserts[0].set_has_nuts(True)
    
    print("\n📦 Order Contents:")
    for dessert in desserts:
        print(f"  - {dessert.get_name()}")
    
    # VISITOR 1: Price Calculator
    print_header("VISITOR #1: PRICE CALCULATION")
    price_visitor = PriceCalculatorVisitor()
    for dessert in desserts:
        dessert.accept(price_visitor)
    print(f"\n💰 TOTAL PRICE: ${price_visitor.get_total():.2f}")
    
    # VISITOR 2: Nutrition Calculator
    print_header("VISITOR #2: NUTRITION INFORMATION")
    nutrition_visitor = NutritionCalculatorVisitor()
    for dessert in desserts:
        dessert.accept(nutrition_visitor)
    print(f"\n🍎 TOTAL CALORIES: ~{nutrition_visitor.get_total()} cal")
    
    # VISITOR 3: Allergen Checker
    print_header("VISITOR #3: ALLERGEN CHECK")
    allergen_visitor = AllergenCheckerVisitor()
    for dessert in desserts:
        dessert.accept(allergen_visitor)
    allergen_visitor.print_report()
    
    # VISITOR 4: Discount Calculator (15% off)
    print_header("VISITOR #4: DISCOUNT APPLICATION (15% OFF)")
    discount_visitor = DiscountVisitor(15.0)
    for dessert in desserts:
        dessert.accept(discount_visitor)
    print(f"\n💸 TOTAL DISCOUNT: ${discount_visitor.get_total_saved():.2f}")
    
    # Final price after discount
    final_price = price_visitor.get_total() - discount_visitor.get_total_saved()
    print(f"🎉 FINAL PRICE: ${final_price:.2f}")
    
    # Summary
    print_header("VISITOR PATTERN DEMONSTRATION COMPLETE")
    print("""
✅ Demonstrated Visitor Pattern benefits:
   1. Added new operations (price, nutrition, allergens, discount)
      without modifying dessert classes
   2. Kept related operations together in visitor classes
   3. Easy to add new visitors without changing elements
   4. Separation of concerns: desserts store data, visitors process it
    """)


if __name__ == "__main__":
    main()
