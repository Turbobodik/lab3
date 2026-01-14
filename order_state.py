from abc import ABC, abstractmethod


class OrderState(ABC):
    """Abstract base class for order states"""
    
    @abstractmethod
    def process(self, order):
        """Process the order in current state"""
        pass
    
    @abstractmethod
    def ship(self, order):
        """Ship the order"""
        pass
    
    @abstractmethod
    def deliver(self, order):
        """Deliver the order"""
        pass
    
    @abstractmethod
    def cancel(self, order):
        """Cancel the order"""
        pass
    
    @abstractmethod
    def get_status(self):
        """Get current status name"""
        pass


class NewOrderState(OrderState):
    
    def process(self, order):
        print(f"Order {order.order_id}: Moving from NEW to IN PROCESSING")
        order.set_state(InProcessingState())
        return True
    
    def ship(self, order):
        print(f"Order {order.order_id}: Cannot ship a new order. Must process first.")
        return False
    
    def deliver(self, order):
        print(f"Order {order.order_id}: Cannot deliver a new order. Must process and ship first.")
        return False
    
    def cancel(self, order):
        print(f"Order {order.order_id}: Cancelling new order")
        order.set_state(CancelledState())
        return True
    
    def get_status(self):
        return "NEW"


class InProcessingState(OrderState):
    
    def process(self, order):
        print(f"Order {order.order_id}: Already in processing")
        return False
    
    def ship(self, order):
        print(f"Order {order.order_id}: Moving from IN PROCESSING to SHIPPED")
        order.set_state(ShippedState())
        return True
    
    def deliver(self, order):
        print(f"Order {order.order_id}: Cannot deliver. Must ship first.")
        return False
    
    def cancel(self, order):
        print(f"Order {order.order_id}: Cancelling order in processing")
        order.set_state(CancelledState())
        return True
    
    def get_status(self):
        return "IN PROCESSING"


class ShippedState(OrderState):

    def process(self, order):
        print(f"Order {order.order_id}: Already shipped, cannot process again")
        return False
    
    def ship(self, order):
        print(f"Order {order.order_id}: Already shipped")
        return False
    
    def deliver(self, order):
        print(f"Order {order.order_id}: Moving from SHIPPED to DELIVERED")
        order.set_state(DeliveredState())
        return True
    
    def cancel(self, order):
        print(f"Order {order.order_id}: Cannot cancel a shipped order")
        return False
    
    def get_status(self):
        return "SHIPPED"


class DeliveredState(OrderState):
    
    def process(self, order):
        print(f"Order {order.order_id}: Cannot process an already delivered order")
        return False
    
    def ship(self, order):
        print(f"Order {order.order_id}: Cannot ship an already delivered order")
        return False
    
    def deliver(self, order):
        print(f"Order {order.order_id}: Order already delivered")
        return False
    
    def cancel(self, order):
        print(f"Order {order.order_id}: Cannot cancel a delivered order")
        return False
    
    def get_status(self):
        return "DELIVERED"


class CancelledState(OrderState):
    
    def process(self, order):
        print(f"Order {order.order_id}: Cannot process a cancelled order")
        return False
    
    def ship(self, order):
        print(f"Order {order.order_id}: Cannot ship a cancelled order")
        return False
    
    def deliver(self, order):
        print(f"Order {order.order_id}: Cannot deliver a cancelled order")
        return False
    
    def cancel(self, order):
        print(f"Order {order.order_id}: Order already cancelled")
        return False
    
    def get_status(self):
        return "CANCELLED"
