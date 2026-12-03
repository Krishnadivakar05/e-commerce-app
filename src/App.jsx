import React from "react";
import Products from "./components/Products";
import Cart from "./components/Cart";

function App() {
  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <header className="bg-blue-600 text-white p-4 shadow-md">
        <h1 className="text-2xl font-bold text-center">My E-Commerce Store</h1>
      </header>

      {/* Main Content Area */}
      <main className="container mx-auto py-6 grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Left Side: Product Catalog (Takes 2 columns) */}
        <div className="md:col-span-2">
          <Products />
        </div>

        {/* Right Side: Cart & Checkout (Takes 1 column) */}
        <div>
          <Cart />
        </div>
      </main>
    </div>
  );
}

export default App;