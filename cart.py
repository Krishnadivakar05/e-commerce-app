from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from database import db
import jwt
from bson import ObjectId

router = APIRouter(prefix="/api/cart", tags=["Cart"])
SECRET_KEY = "your_secret_key_here"
ALGORITHM = "HS256"

security = HTTPBearer()

class CartItem(BaseModel):
    product_id: str
    quantity: int

# User-a verify panra general function (Customer / Admin yaara irunthalum)
async def verify_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

# Add item to Cart
@router.post("/")
async def add_to_cart(item: CartItem, user = Depends(verify_user)):
    user_email = user.get("sub")
    
    try:
        prod_obj_id = ObjectId(item.product_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid product ID format")
        
    # Product irukka nu check panrom
    product = await db.products.find_one({"_id": prod_obj_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    cart_entry = {
        "user_email": user_email,
        "product_id": item.product_id,
        "name": product["name"],
        "price": product["price"],
        "quantity": item.quantity,
        "total_price": product["price"] * item.quantity
    }
    
    result = await db.cart.insert_one(cart_entry)
    return {"message": "Item added to cart successfully", "cart_id": str(result.inserted_id)}

# View Cart Items
@router.get("/")
async def get_cart(user = Depends(verify_user)):
    user_email = user.get("sub")
    cart_items = []
    
    async for item in db.cart.find({"user_email": user_email}):
        item["_id"] = str(item["_id"])
        cart_items.append(item)
        
    return {"cart_items": cart_items}