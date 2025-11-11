# Confectionery Management System - Visitor Pattern

## 📋 Project Description
A confectionery management system demonstrating the **Visitor Pattern** and Clean Code principles in Python.

## 🎯 Visitor Pattern Implementation

### What is the Visitor Pattern?

The **Visitor Pattern** is a behavioral design pattern that lets you separate algorithms from the objects on which they operate. It allows adding new operations to existing object structures without modifying those structures.

### Key Components:

1. **Visitor Interface** (`DessertVisitor`) - defines visit operations for each element type
2. **Concrete Visitors** - implement specific operations (price calculation, nutrition info, etc.)
3. **Element Interface** (`DessertElement`) - defines accept() method
4. **Concrete Elements** - dessert types (Cake, Cookie, Pastry) that accept visitors

---

## 🏗️ Architecture

### Element Hierarchy
```
DessertElement (Abstract)
├── Cake (base_price, weight, allergens)
├── Cookie (base_price, quantity, allergens)
└── Pastry (base_price, pieces, allergens)
```

### Visitor Hierarchy
```
DessertVisitor (Interface)
├── PriceCalculatorVisitor - calculates total price
├── NutritionCalculatorVisitor - calculates calories
├── AllergenCheckerVisitor - checks for allergens
└── DiscountVisitor - applies discounts
```

---

## 💡 How It Works

### Double Dispatch Mechanism

```python
# 1. Client calls accept() on element
cake.accept(price_visitor)

# 2. Element calls appropriate visit method
def accept(self, visitor):
    visitor.visit_cake(self)  # Double dispatch!

# 3. Visitor performs operation
def visit_cake(self, cake):
    price = cake.base_price + (cake.weight * 100)
    self.total_price += price
```

---

## 🎨 Implemented Visitors

### 1. **PriceCalculatorVisitor**
**Purpose:** Calculate total price for all desserts

**Logic:**
- Cake: base_price + (weight × 100)
- Cookie: base_price × quantity
- Pastry: base_price × pieces

**Output:** Total order price

---

### 2. **NutritionCalculatorVisitor**
**Purpose:** Calculate nutritional information

**Logic:**
- Cake: ~350 cal per 100g
- Cookie: ~50 cal per piece
- Pastry: ~200 cal per piece

**Output:** Total calories

---

### 3. **AllergenCheckerVisitor**
**Purpose:** Identify allergens in order

**Logic:**
- Checks each dessert for nuts and gluten
- Collects items containing allergens

**Output:** Allergen report

---

### 4. **DiscountVisitor**
**Purpose:** Calculate discounts

**Logic:**
- Applies percentage discount to each item
- Tracks total savings

**Output:** Total discount amount

---

## ✨ Clean Code Principles

### 1. **Single Responsibility Principle**
- Each visitor handles ONE type of operation
- Elements store data, visitors process it

### 2. **Open/Closed Principle**
- **Open for extension:** Add new visitors without modifying elements
- **Closed for modification:** Element classes don't change

### 3. **Separation of Concerns**
- Data structure (desserts) separated from algorithms (visitors)
- Each concern in its own class

### 4. **Type Hints & Documentation**
- Full type annotations for clarity
- Docstrings for all classes and methods

### 5. **Meaningful Names**
- `PriceCalculatorVisitor` vs `Visitor1`
- `accept()` and `visit_cake()` express intent clearly

---

## 🚀 Running the Program

```bash
python main.py
```

## 📊 UML Diagram
See file `diagram.puml` - UML class diagram showing Visitor Pattern structure
