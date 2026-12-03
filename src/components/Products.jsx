import React, { useEffect, useState } from "react";
import { fetchProducts, addToCart } from "../services/api";

export default function ProductList() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProducts()
      .then((data) => {
        setProducts(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Error fetching products:", err);
        setLoading(false);
      });
  }, []);

  const handleAddToCart = async (product) => {
    const cartData = {
      user_email: "test@gmail.com",
      product_id: product.id || product._id,
      quantity: 1,
    };
    try {
      const result = await addToCart(cartData);
      alert("Product added to cart successfully!");
    } catch (err) {
      console.error("Error adding to cart:", err);
    }
  };

  if (loading) return <div className="p-4">Loading products...</div>;

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Product Catalog</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {products.map((product) => (
          <div key={product.id || product._id} className="border p-4 rounded shadow">
            <h3 className="font-semibold text-lg">{product.name}</h3>
            <p className="text-gray-600">Price: ₹{product.price}</p>
            <button
              onClick={() => handleAddToCart(product)}
              className="mt-3 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
            >
              Add to Cart
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}