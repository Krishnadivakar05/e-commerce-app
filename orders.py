from fastapi import APIRouter, HTTPException, status
from database import database
from models import CartItem, OrderCreate
from bson import ObjectId

router = APIRouter(prefix="/api/orders", tags=["Cart & Orders"])

cart_collection = database["cart"]
orders_collection = database["orders"]
products_collection = database["products"]

# 1. Add to Cart
@router.post("/cart/add")
async def add_to_cart(item: CartItem):
    existing_item = await cart_collection.find_one({"user_email": item.user_email, "product_id": item.product_id})
    
    if existing_item:
        await cart_collection.update_one(
            {"_id": existing_item["_id"]},
            {"$inc": {"quantity": item.quantity}}
        )
        return {"message": "Cart updated successfully!"}
    
    cart_data = item.dict()
    await cart_collection.insert_one(cart_data)
    return {"message": "Product added to cart successfully!"}

# 2. View Cart
@router.get("/cart/{user_email}")
async def get_cart(user_email: str):
    items = []
    async for item in cart_collection.find({"user_email": user_email}):
        item["id"] = str(item["_id"])
        del item["_id"]
        items.append(item)
    return items

# 3. Checkout / Place Order
@router.post("/checkout")
async def checkout(order_data: OrderCreate):
    cart_items = []
    async for item in cart_collection.find({"user_email": order_data.user_email}):
        cart_items.append(item)
        
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty!")

    total_price = 0
    order_items = []

    for item in cart_items:
        product = await products_collection.find_one({"_id": ObjectId(item["product_id"])})
        if product:
            item_total = product["price"] * item["quantity"]
            total_price += item_total
            order_items.append({
                "product_id": item["product_id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": item["quantity"]
            })

    new_order = {
        "user_email": order_data.user_email,
        "items": order_items,
        "total_amount": total_price,
        "shipping_address": order_data.shipping_address,
        "status": "Placed"
    }

    result = await orders_collection.insert_one(new_order)
    
    # Empty user's cart after checkout
    await cart_collection.delete_many({"user_email": order_data.user_email})

    return {
        "message": "Order placed successfully!",
        "order_id": str(result.inserted_id),
        "total_amount": total_price
    }

# 4. View User Orders (Order Tracking)
@router.get("/user/{user_email}")
async def get_user_orders(user_email: str):
    orders = []
    async for order in orders_collection.find({"user_email": user_email}):
        order["id"] = str(order["_id"])
        del order["_id"]
        orders.append(order)
    return orders