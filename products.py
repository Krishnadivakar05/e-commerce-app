from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from database import db
import jwt
from bson import ObjectId

router = APIRouter(prefix="/api/products", tags=["Products"])
SECRET_KEY = "your_secret_key_here"
ALGORITHM = "HS256"

security = HTTPBearer()

class Product(BaseModel):
    name: str
    description: str
    price: float
    stock: int
    category: str

# Admin mattum thaan access panna mudiyum-nu verify panra function
async def verify_admin(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Role admin-a irukka nu check panrom
        if payload.get("role") != "admin":
            raise HTTPException(status_code=403, detail="Admin privileges required")
            
        return payload
    except HTTPException as he:
        raise he
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

@router.get("/")
async def get_products():
    products = []
    async for product in db.products.find():
        product["_id"] = str(product["_id"])
        products.append(product)
    return products

# Add Product (Admin Only)
@router.post("/")
async def add_product(product: Product, admin = Depends(verify_admin)):
    product_dict = product.dict()
    result = await db.products.insert_one(product_dict)
    return {"message": "Product added successfully", "id": str(result.inserted_id)}

# Update Product (Admin Only)
@router.put("/{product_id}")
async def update_product(product_id: str, product: Product, admin = Depends(verify_admin)):
    try:
        obj_id = ObjectId(product_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid product ID format")
        
    product_dict = product.dict()
    result = await db.products.update_one({"_id": obj_id}, {"$set": product_dict})
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
        
    return {"message": "Product updated successfully"}