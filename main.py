"""
Demo application for Order Management System
Demonstrates Facade and State design patterns
"""
from models import Product, Customer
from order_facade import OrderFacade


def main():
    print("=" * 60)
    print("E-COMMERCE ORDER MANAGEMENT SYSTEM")
    print("Demonstrating Facade and State Design Patterns")
    print("=" * 60)
    
    shop = OrderFacade()
    
    # Setup: Add products
    print("\n--- Setting up products ---")
    shop.add_product(Product("P001", "Laptop", 999.99, 10))
    shop.add_product(Product("P002", "Mouse", 29.99, 50))
    shop.add_product(Product("P003", "Keyboard", 79.99, 30))
    shop.add_product(Product("P004", "Monitor", 299.99, 15))
    
    # Setup: Register customers
    print("\n--- Registering customers ---")
    shop.register_customer(Customer("C001", "John Doe", "john@example.com", "123 Main St"))
    shop.register_customer(Customer("C002", "Jane Smith", "jane@example.com", "456 Oak Ave"))
    
    # Customer operations using Facade 
    print("\n" + "=" * 60)
    print("CUSTOMER OPERATIONS (Using Facade Pattern)")
    print("=" * 60)
    
    # Customer 1 places an order
    print("\n--- Customer 1: Placing Order ---")
    order1_id = shop.place_order("C001", [
        {"product_id": "P001", "quantity": 1},
        {"product_id": "P002", "quantity": 2}
    ])
    
    # Customer 1 tracks order
    print("\n--- Customer 1: Tracking Order ---")
    shop.track_order(order1_id)
    
    # Customer 2 places an order
    print("\n--- Customer 2: Placing Order ---")
    order2_id = shop.place_order("C002", [
        {"product_id": "P003", "quantity": 1},
        {"product_id": "P004", "quantity": 1}
    ])
    
    # Staff operations (order lifecycle using State pattern)
    print("\n" + "=" * 60)
    print("STAFF OPERATIONS (Using State Pattern)")
    print("=" * 60)
    
    # Process order 1
    print("\n--- Staff: Processing Order 1 ---")
    shop.process_order(order1_id)
    shop.track_order(order1_id)
    
    # Ship order 1
    print("\n--- Staff: Shipping Order 1 ---")
    shop.ship_order(order1_id)
    shop.track_order(order1_id)
    
    # Deliver order 1
    print("\n--- Staff: Delivering Order 1 ---")
    shop.deliver_order(order1_id)
    shop.track_order(order1_id)
    
    # Process order 2
    print("\n--- Staff: Processing Order 2 ---")
    shop.process_order(order2_id)
    shop.track_order(order2_id)
    
    # Try invalid operations (demonstrating state constraints)
    print("\n" + "=" * 60)
    print("DEMONSTRATING STATE CONSTRAINTS")
    print("=" * 60)
    
    print("\n--- Trying to ship order 2 without processing ---")
    # Reset order 2 to new state for demo
    order2 = shop.get_order_details(order2_id)
    from order_state import NewOrderState
    order2.set_state(NewOrderState())
    shop.ship_order(order2_id)  # Should fail
    
    print("\n--- Trying to cancel a delivered order ---")
    shop.cancel_order(order1_id)  # Should fail (already delivered)
    
    # Cancel order 2 (valid operation)
    print("\n--- Cancelling Order 2 (valid) ---")
    shop.cancel_order(order2_id)
    shop.track_order(order2_id)
    
    # Show all orders
    print("\n" + "=" * 60)
    print("ALL ORDERS SUMMARY")
    print("=" * 60)
    shop.list_orders()
    
    # Show product availability
    print("\n" + "=" * 60)
    print("PRODUCT AVAILABILITY")
    print("=" * 60)
    shop.list_products()
    
    # Show detailed order information
    print("\n" + "=" * 60)
    print("DETAILED ORDER INFORMATION")
    print("=" * 60)
    order1 = shop.get_order_details(order1_id)
    print(f"\n{order1}")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
