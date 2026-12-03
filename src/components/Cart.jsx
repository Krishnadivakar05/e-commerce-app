import React, { useEffect, useState } from "react";
import { checkoutOrder } from "../services/api";

export default function Cart() {
  const [cartItems, setCartItems] = useState([]);
  const [loading, setLoading] = useState(false);

  // Note: Neenga database-la irunthu cart items fetch panra API ezhuthiruntha anga inga call pannalam.
  // Ippo checkout button mattum test panrathuku oru sample setup:

  const handleCheckout = async () => {
    setLoading(true);
    const checkoutData = {
      user_email: "test@gmail.com",
    };
    try {
      const result = await checkoutOrder(checkoutData);
      alert("Order placed successfully! 🎉");
    } catch (err) {
      console.error("Error during checkout:", err);
      alert("Checkout failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 max-w-2xl mx-auto">
      <h2 className="text-2xl font-bold mb-4">Your Shopping Cart</h2>
      
      <div className="border p-4 rounded shadow bg-white mb-4">
        <p className="text-gray-700 mb-2">User: test@gmail.com</p>
        <p className="text-sm text-gray-500 mb-4">Ready to complete your purchase?</p>
        
        <button
          onClick={handleCheckout}
          disabled={loading}
          className="bg-green-600 text-white px-6 py-2 rounded hover:bg-green-700 font-semibold"
        >
          {loading ? "Processing..." : "Checkout Order"}
        </button>
      </div>
    </div>
  );
}