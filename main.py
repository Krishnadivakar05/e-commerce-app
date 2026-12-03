from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import auth
import products
import cart
import orders

app = FastAPI()

# CORS Middleware (Frontend-ku allow panrathukku)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers-a include panrathu
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)

@app.get("/")
def read_root():
    return {"message": "E-Commerce API is running successfully!"}