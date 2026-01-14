from typing import List
from datetime import datetime
from models import Customer, OrderItem
from order_state import NewOrderState


class Order:
    
    def __init__(self, order_id: str, customer: Customer, items: List[OrderItem]):
        self.order_id = order_id
        self.customer = customer
        self.items = items
        self.created_at = datetime.now()
        self._state = NewOrderState()
    
    def set_state(self, state):
        """Set the current state of the order"""
        self._state = state
    
    def get_state(self):
        """Get the current state"""
        return self._state
    
    def get_status(self):
        """Get current status as string"""
        return self._state.get_status()
    
    def process(self):
        """Process the order"""
        return self._state.process(self)
    
    def ship(self):
        """Ship the order"""
        return self._state.ship(self)
    
    def deliver(self):
        """Deliver the order"""
        return self._state.deliver(self)
    
    def cancel(self):
        """Cancel the order"""
        return self._state.cancel(self)
    
    def get_total(self):
        """Calculate total order amount"""
        return sum(item.get_total() for item in self.items)
    
    def __str__(self):
        items_str = "\n  ".join(str(item) for item in self.items)
        return f"Order {self.order_id}\n" \
               f"Customer: {self.customer.name}\n" \
               f"Status: {self.get_status()}\n" \
               f"Items:\n  {items_str}\n" \
               f"Total: ${self.get_total():.2f}\n" \
               f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
