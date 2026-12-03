const API_BASE_URL = "http://127.0.0.1:8000";

// 1. Get Products
export const fetchProducts = async () => {
  const response = await fetch(`${API_BASE_URL}/api/products`);
  return response.json();
};

// 2. Add to Cart
export const addToCart = async (cartData) => {
  const response = await fetch(`${API_BASE_URL}/api/orders/cart/add`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cartData),
  });
  return response.json();
};

// 3. Checkout
export const checkoutOrder = async (checkoutData) => {
  const response = await fetch(`${API_BASE_URL}/api/orders/checkout`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(checkoutData),
  });
  return response.json();
};