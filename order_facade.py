from typing import List, Optional
from models import Customer, Product, OrderItem
from order import Order
from order_state import NewOrderState


class OrderFacade:
    
    def __init__(self):
        self._orders = {}  # Dictionary to store orders by order_id
        self._products = {}  # Dictionary to store products by product_id
        self._customers = {}  # Dictionary to store customers by customer_id
        self._next_order_id = 1
    
    def add_product(self, product: Product):
        """Add a product to the system"""
        self._products[product.product_id] = product
        print(f"Product added: {product}")
    
    def register_customer(self, customer: Customer):
        """Register a customer in the system"""
        self._customers[customer.customer_id] = customer
        print(f"Customer registered: {customer}")
    
    def place_order(self, customer_id: str, items: List[dict]) -> Optional[str]:
        """
        Simplified method to place an order.
        Items should be a list of dicts with 'product_id' and 'quantity'
        Returns order_id if successful, None otherwise
        """
        # Validate customer
        if customer_id not in self._customers:
            print(f"Error: Customer {customer_id} not found")
            return None
        
        customer = self._customers[customer_id]
        
        # Validate and create order items
        order_items = []
        for item in items:
            product_id = item.get('product_id')
            quantity = item.get('quantity', 1)
            
            if product_id not in self._products:
                print(f"Error: Product {product_id} not found")
                return None
            
            product = self._products[product_id]
            
            if product.stock < quantity:
                print(f"Error: Insufficient stock for {product.name}. Available: {product.stock}, Requested: {quantity}")
                return None
            
            order_items.append(OrderItem(product, quantity))
            # Update stock
            product.stock -= quantity
        
        # Create order
        order_id = f"ORD-{self._next_order_id:04d}"
        self._next_order_id += 1
        
        order = Order(order_id, customer, order_items)
        self._orders[order_id] = order
        
        print(f"\n[SUCCESS] Order {order_id} placed successfully!")
        print(f"  Status: {order.get_status()}")
        print(f"  Total: ${order.get_total():.2f}")
        
        return order_id
    
    def track_order(self, order_id: str) -> Optional[str]:
        """
        Simplified method to track order status.
        Returns status string if order exists, None otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return None
        
        order = self._orders[order_id]
        status = order.get_status()
        
        print(f"\nOrder {order_id} Status: {status}")
        print(f"Customer: {order.customer.name}")
        print(f"Total: ${order.get_total():.2f}")
        
        return status
    
    def get_order_details(self, order_id: str) -> Optional[Order]:
        """
        Get full order details.
        Returns Order object if found, None otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return None
        
        return self._orders[order_id]
    
    def process_order(self, order_id: str) -> bool:
        """
        Process an order 
        Returns True if successful, False otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return False
        
        return self._orders[order_id].process()
    
    def ship_order(self, order_id: str) -> bool:
        """
        Ship an order 
        Returns True if successful, False otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return False
        
        return self._orders[order_id].ship()
    
    def deliver_order(self, order_id: str) -> bool:
        """
        Mark order as delivered
        Returns True if successful, False otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return False
        
        return self._orders[order_id].deliver()
    
    def cancel_order(self, order_id: str) -> bool:
        """
        Cancel an order.
        Returns True if successful, False otherwise
        """
        if order_id not in self._orders:
            print(f"Error: Order {order_id} not found")
            return False
        
        success = self._orders[order_id].cancel()
        if success:
            # Restore stock for cancelled items
            order = self._orders[order_id]
            for item in order.items:
                item.product.stock += item.quantity
            print(f"Stock restored for cancelled order {order_id}")
        
        return success
    
    def list_products(self):
        """List all available products"""
        print("\n=== Available Products ===")
        for product in self._products.values():
            print(f"  {product.product_id}: {product.name} - ${product.price:.2f} (Stock: {product.stock})")
    
    def list_orders(self):
        print("\n=== All Orders ===")
        for order_id, order in self._orders.items():
            print(f"  {order_id}: {order.customer.name} - {order.get_status()} - ${order.get_total():.2f}")
