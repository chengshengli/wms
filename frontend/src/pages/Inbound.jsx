import React, { useState, useEffect } from 'react';
import api from '../api';

const Inbound = () => {
    const [orders, setOrders] = useState([]);
    const [newOrder, setNewOrder] = useState({ reference_id: '', items: [] });
    const [products, setProducts] = useState([]);
    const [tempItem, setTempItem] = useState({ product_id: '', quantity_expected: 0 });

    useEffect(() => {
        fetchOrders();
        fetchProducts();
    }, []);

    const fetchOrders = async () => {
        const response = await api.get('/inbound/');
        setOrders(response.data);
    };

    const fetchProducts = async () => {
        const response = await api.get('/products/');
        setProducts(response.data);
    };

    const addItem = () => {
        if (tempItem.product_id && tempItem.quantity_expected > 0) {
            setNewOrder({ ...newOrder, items: [...newOrder.items, tempItem] });
            setTempItem({ product_id: '', quantity_expected: 0 });
        }
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        await api.post('/inbound/', newOrder);
        fetchOrders();
        setNewOrder({ reference_id: '', items: [] });
    };

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-3xl font-bold mb-4">Inbound Orders</h1>

            <div className="bg-white p-6 rounded shadow mb-6">
                <h2 className="text-xl font-bold mb-4">Create Inbound Order</h2>
                <div className="mb-4">
                    <input
                        type="text"
                        placeholder="Reference ID"
                        className="border p-2 rounded w-full"
                        value={newOrder.reference_id}
                        onChange={(e) => setNewOrder({...newOrder, reference_id: e.target.value})}
                    />
                </div>

                <div className="flex gap-2 mb-4">
                    <select
                        className="border p-2 rounded w-1/2"
                        value={tempItem.product_id}
                        onChange={(e) => setTempItem({...tempItem, product_id: parseInt(e.target.value)})}
                    >
                        <option value="">Select Product</option>
                        {products.map(p => <option key={p.id} value={p.id}>{p.sku} - {p.name}</option>)}
                    </select>
                    <input
                        type="number"
                        placeholder="Quantity"
                        className="border p-2 rounded w-1/4"
                        value={tempItem.quantity_expected}
                        onChange={(e) => setTempItem({...tempItem, quantity_expected: parseInt(e.target.value)})}
                    />
                    <button onClick={addItem} className="bg-green-500 text-white p-2 rounded">Add Item</button>
                </div>

                <ul className="mb-4">
                    {newOrder.items.map((item, idx) => (
                        <li key={idx} className="text-sm text-gray-600">
                             Product ID: {item.product_id}, Qty: {item.quantity_expected}
                        </li>
                    ))}
                </ul>

                <button onClick={handleSubmit} className="bg-blue-500 text-white p-2 rounded w-full">Create Order</button>
            </div>

            <div className="bg-white p-6 rounded shadow">
                <h2 className="text-xl font-bold mb-4">Order History</h2>
                <ul>
                    {orders.map(order => (
                        <li key={order.id} className="border-b p-2">
                            <span className="font-bold">{order.reference_id}</span> - {order.status} ({order.created_at})
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

export default Inbound;
