from pydantic import BaseModel
from typing import Optional, List

# 1. Auth Models
class UserRegister(BaseModel):
    email: str
    password: str
    role: str = "customer"

class UserLogin(BaseModel):
    email: str
    password: str

# 2. Product Models
class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    category: str

# 3. Cart Models
class CartItem(BaseModel):
    product_id: str
    user_email: str
    quantity: int = 1

# 4. Order Models
class OrderCreate(BaseModel):
    user_email: str
    shipping_address: str