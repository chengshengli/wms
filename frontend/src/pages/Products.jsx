import React, { useState, useEffect } from 'react';
import api from '../api';

const Products = () => {
    const [products, setProducts] = useState([]);
    const [newProduct, setNewProduct] = useState({ sku: '', name: '', description: '', weight: 0, dimensions: '' });

    useEffect(() => {
        fetchProducts();
    }, []);

    const fetchProducts = async () => {
        try {
            const response = await api.get('/products/');
            setProducts(response.data);
        } catch (error) {
            console.error('Error fetching products:', error);
        }
    };

    const handleInputChange = (e) => {
        setNewProduct({ ...newProduct, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await api.post('/products/', newProduct);
            fetchProducts();
            setNewProduct({ sku: '', name: '', description: '', weight: 0, dimensions: '' });
        } catch (error) {
            console.error('Error creating product:', error);
            alert('Error creating product. Check console.');
        }
    };

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-3xl font-bold mb-4">Product Management</h1>

            <div className="bg-white p-6 rounded shadow mb-6">
                <h2 className="text-xl font-bold mb-4">Add New Product</h2>
                <form onSubmit={handleSubmit} className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <input type="text" name="sku" placeholder="SKU" value={newProduct.sku} onChange={handleInputChange} className="border p-2 rounded" required />
                    <input type="text" name="name" placeholder="Product Name" value={newProduct.name} onChange={handleInputChange} className="border p-2 rounded" required />
                    <input type="text" name="description" placeholder="Description" value={newProduct.description} onChange={handleInputChange} className="border p-2 rounded" />
                    <input type="number" name="weight" placeholder="Weight (kg)" value={newProduct.weight} onChange={handleInputChange} className="border p-2 rounded" />
                    <input type="text" name="dimensions" placeholder="Dimensions (LxWxH)" value={newProduct.dimensions} onChange={handleInputChange} className="border p-2 rounded" />
                    <button type="submit" className="bg-blue-500 text-white p-2 rounded hover:bg-blue-600">Add Product</button>
                </form>
            </div>

            <div className="bg-white p-6 rounded shadow">
                <h2 className="text-xl font-bold mb-4">Product List</h2>
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr>
                            <th className="border-b p-2">ID</th>
                            <th className="border-b p-2">SKU</th>
                            <th className="border-b p-2">Name</th>
                            <th className="border-b p-2">Description</th>
                            <th className="border-b p-2">Weight</th>
                        </tr>
                    </thead>
                    <tbody>
                        {products.map((product) => (
                            <tr key={product.id} className="hover:bg-gray-50">
                                <td className="border-b p-2">{product.id}</td>
                                <td className="border-b p-2">{product.sku}</td>
                                <td className="border-b p-2">{product.name}</td>
                                <td className="border-b p-2">{product.description}</td>
                                <td className="border-b p-2">{product.weight}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default Products;
