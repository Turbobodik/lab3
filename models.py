from dataclasses import dataclass
from typing import List
from datetime import datetime


@dataclass
class Product:
    """Represents a product in the store"""
    product_id: str
    name: str
    price: float
    stock: int
    
    def __str__(self):
        return f"{self.name} (${self.price:.2f})"


@dataclass
class OrderItem:
    """Represents an item in an order"""
    product: Product
    quantity: int
    
    def get_total(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return f"{self.product.name} x{self.quantity} = ${self.get_total():.2f}"


@dataclass
class Customer:
    """Represents a customer"""
    customer_id: str
    name: str
    email: str
    address: str
    
    def __str__(self):
        return f"{self.name} ({self.email})"
