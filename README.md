# FastAPI with Apps Architecture - Complete Example

This project demonstrates how to organize FastAPI projects using **feature-based apps architecture**, similar to Django's app pattern but adapted for FastAPI.

## Project Structure

```
fastapi_apps_project/
├── main.py                        # FastAPI app entry point
├── config.py                      # Application settings
├── database.py                    # Database configuration
├── requirements.txt               # Dependencies
│
└── apps/                          # Feature-based organization
    ├── core/                      # Shared utilities
    │   ├── models.py             # Base models (TimestampedModel)
    │   ├── exceptions.py         # Custom exceptions
    │   └── dependencies.py       # Global dependencies
    │
    ├── users/                     # User management app
    │   ├── models.py             # User SQLAlchemy model
    │   ├── schemas.py            # User Pydantic schemas
    │   ├── repository.py         # User database operations
    │   ├── services.py           # User business logic
    │   ├── router.py             # User API endpoints
    │   └── dependencies.py       # User DI configuration
    │
    ├── products/                  # Product catalog app
    │   ├── models.py
    │   ├── schemas.py
    │   ├── repository.py
    │   ├── services.py
    │   ├── router.py
    │   └── dependencies.py
    │
    └── orders/                    # Order management app
        ├── models.py             # Order model (references users & products)
        ├── schemas.py
        ├── repository.py
        ├── services.py           # Cross-app business logic
        ├── router.py
        └── dependencies.py       # Injects dependencies from other apps
```

## Architecture: Apps Pattern

### What is an "App"?

An **app** is a self-contained module focused on ONE business domain/feature. Each app has:

- **models.py** - SQLAlchemy models (database schema)
- **schemas.py** - Pydantic models (validation/serialization)
- **repository.py** - Database operations (CRUD)
- **services.py** - Business logic
- **router.py** - API endpoints
- **dependencies.py** - Dependency injection setup

### Three Apps in This Project

**1. Users App** (`apps/users/`)
- Manages user accounts
- Authentication and authorization
- User CRUD operations
- Independent domain

**2. Products App** (`apps/products/`)
- Product catalog
- Inventory management
- Product CRUD operations
- Independent domain

**3. Orders App** (`apps/orders/`)
- Order management
- **Demonstrates cross-app dependencies**
- Uses UserRepository from users app
- Uses ProductRepository from products app
- Shows how apps communicate

## Key Features Demonstrated

### ✅ Feature-Based Organization
Each app is self-contained with all its layers:
```
apps/users/
├── models.py       → Database
├── schemas.py      → Validation
├── repository.py   → Data access
├── services.py     → Business logic
├── router.py       → HTTP endpoints
└── dependencies.py → DI setup
```

### ✅ Cross-App Communication
The `orders` app shows how to use functionality from other apps:

```python
# apps/orders/services.py
from apps.users.repository import UserRepository
from apps.products.repository import ProductRepository

class OrderService:
    def __init__(self, order_repo, user_repo, product_repo):
        self.order_repo = order_repo
        self.user_repo = user_repo      # From users app
        self.product_repo = product_repo  # From products app
```

### ✅ Dependency Injection Across Apps

```python
# apps/orders/dependencies.py
from apps.users.dependencies import get_user_repository
from apps.products.dependencies import get_product_repository

def get_order_service(
    order_repo = Depends(get_order_repository),
    user_repo = Depends(get_user_repository),      # From users app
    product_repo = Depends(get_product_repository)  # From products app
):
    return OrderService(order_repo, user_repo, product_repo)
```

### ✅ Shared Core Utilities
Common code lives in `apps/core/`:
- `TimestampedModel` - Base model with created_at/updated_at
- Custom exceptions - ValidationError, NotFoundError
- Global dependencies - get_db

## Setup & Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
uvicorn main:app --reload
```

Server runs at: `http://localhost:8000`

### 3. Explore the API

Visit: `http://localhost:8000/docs` for interactive Swagger documentation

## API Endpoints

### Users (`/api/users`)
- `POST /api/users/` - Create user
- `GET /api/users/` - List all users
- `GET /api/users/{id}` - Get user by ID
- `PUT /api/users/{id}` - Update user
- `DELETE /api/users/{id}` - Delete user

### Products (`/api/products`)
- `POST /api/products/` - Create product
- `GET /api/products/` - List all products
- `GET /api/products/{id}` - Get product by ID
- `PUT /api/products/{id}` - Update product
- `DELETE /api/products/{id}` - Delete product

### Orders (`/api/orders`)
- `POST /api/orders/` - Create order (validates user & product)
- `GET /api/orders/` - List all orders
- `GET /api/orders/{id}` - Get order by ID
- `GET /api/orders/user/{user_id}` - Get user's orders
- `POST /api/orders/{id}/complete` - Complete order
- `POST /api/orders/{id}/cancel` - Cancel order (restores stock)

## Example Usage

### 1. Create a User

```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "alice@example.com",
    "password": "securepass123",
    "full_name": "Alice Smith"
  }'
```

### 2. Create a Product

```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "stock": 10
  }'
```

### 3. Create an Order (Cross-App Operation)

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "product_id": 1,
    "quantity": 2
  }'
```

**What happens:**
- Validates user exists (users app)
- Validates product exists and has stock (products app)
- Calculates total amount
- Reduces product stock
- Creates order

### 4. Cancel Order (Cross-App Operation)

```bash
curl -X POST http://localhost:8000/api/orders/1/cancel
```

**What happens:**
- Finds order
- Restores product stock (products app)
- Updates order status to cancelled

## Business Logic Examples

### User Creation (users app)
```python
def create_user(self, user_data: UserCreate):
    # Business rule: Email must be unique
    if self.user_repo.get_by_email(user_data.email):
        raise ValidationError("Email already registered")
    
    # Business logic: Hash password
    hashed_password = pwd_context.hash(user_data.password)
    
    return self.user_repo.create(...)
```

### Order Creation (cross-app business logic)
```python
def create_order(self, order_data: OrderCreate):
    # Validate user exists (users app)
    user = self.user_repo.get_by_id(order_data.user_id)
    if not user or not user.is_active:
        raise ValidationError("User not active")
    
    # Validate product (products app)
    product = self.product_repo.get_by_id(order_data.product_id)
    if not product or product.stock < order_data.quantity:
        raise ValidationError("Insufficient stock")
    
    # Create order
    total = order_data.quantity * product.price
    order = self.order_repo.create(...)
    
    # Update stock (products app)
    product.stock -= order_data.quantity
    self.product_repo.update(product)
    
    return order
```

## Comparison: Simple vs Apps Structure

### Simple Structure (Good for <15 endpoints)
```
app/
├── main.py
├── models.py          # All models
├── schemas.py         # All schemas
├── services.py        # All services
├── repositories.py    # All repositories
└── routers.py         # All routers
```

### Apps Structure (Better for 15+ endpoints)
```
apps/
├── users/
│   ├── models.py      # User models only
│   ├── schemas.py     # User schemas only
│   ├── services.py    # User logic only
│   └── ...
├── products/
│   └── ...            # Product-related code
└── orders/
    └── ...            # Order-related code
```

## Benefits of Apps Architecture

✅ **Better Organization** - Related code grouped together
✅ **Easier Navigation** - Know exactly where to find user code
✅ **Team Collaboration** - Different devs work on different apps
✅ **Reusability** - Copy entire app to another project
✅ **Clear Boundaries** - Each app is a bounded context
✅ **Scalability** - Can split into microservices later
✅ **Testability** - Test each app independently

## When to Use Apps Pattern

**Use it when:**
- ✅ Project has multiple distinct features
- ✅ Team has 3+ developers
- ✅ 15+ API endpoints
- ✅ Long-term project that will grow
- ✅ Want clear domain separation

**Skip it when:**
- ❌ Tiny project (<10 endpoints)
- ❌ Solo developer on prototype
- ❌ Single-purpose microservice

## App Communication Rules

### ✅ DO:
1. **Import from other apps** when needed
2. **Use dependency injection** for cross-app dependencies
3. **Keep business logic in services** - even when crossing apps
4. **Share utilities via core/** - Base classes, exceptions

### ❌ DON'T:
1. **Circular dependencies** - App A imports from App B which imports from App A
2. **Tight coupling** - Every app depending on every other app
3. **Bypass services** - Always go through service layer, not direct repository access

## Project Evolution Path

### Phase 1: Start Simple (0-10 endpoints)
```python
# Single file approach
# main.py with everything
```

### Phase 2: Add Layers (10-20 endpoints)
```python
# Separate files by layer
# models.py, services.py, routers.py
```

### Phase 3: Introduce Apps (20+ endpoints)
```python
# Feature-based organization
# apps/users/, apps/products/, apps/orders/
```

### Phase 4: Microservices (Scale)
```python
# Each app becomes its own service
# users-service, products-service, orders-service
```

## Key Takeaways

1. **Apps = Features** - Organize by domain, not technical layer
2. **Each app is self-contained** - Complete stack from DB to API
3. **Cross-app communication is normal** - Use dependency injection
4. **Shared code goes in core/** - Base models, exceptions, utilities
5. **Scales from small to large** - Start simple, grow into apps

## Next Steps

1. Add authentication (JWT tokens)
2. Add more apps (payments, shipping, reviews)
3. Implement caching
4. Add background tasks (Celery)
5. Split into microservices if needed

---

This is FastAPI with Django-style apps organization - the best of both worlds!
