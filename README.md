# Lab 3: E-Commerce Order Management System

Implementation of **Facade** and **State** design patterns for an order management system.

## Design Patterns

### 1. Facade Pattern (`order_facade.py`)
Provides a simplified interface for customers to interact with the order system:
- `place_order()` - Easy order placement
- `track_order()` - Simple status tracking
- `cancel_order()` - Order cancellation

### 2. State Pattern (`order_state.py`)
Models order lifecycle through different states:
- **NEW** → **IN PROCESSING** → **SHIPPED** → **DELIVERED**
- Can be **CANCELLED** from NEW or IN PROCESSING states
- Each state defines valid operations and prevents invalid ones

## Project Structure

```
├── models.py          # Data models (Product, Customer, OrderItem)
├── order_state.py     # State pattern implementation
├── order.py           # Order class using State pattern
├── order_facade.py    # Facade pattern implementation
└── main.py            # Demo application
```

## How to Run

```bash
python main.py
```
