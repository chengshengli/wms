import React, { useState, useEffect } from 'react';
import api from '../api';

const Outbound = () => {
    const [orders, setOrders] = useState([]);
    const [newOrder, setNewOrder] = useState({ order_id: '', customer_name: '', address: '', items: [] });
    const [products, setProducts] = useState([]);
    const [tempItem, setTempItem] = useState({ product_id: '', quantity: 0 });

    useEffect(() => {
        fetchOrders();
        fetchProducts();
    }, []);

    const fetchOrders = async () => {
        const response = await api.get('/outbound/');
        setOrders(response.data);
    };

    const fetchProducts = async () => {
        const response = await api.get('/products/');
        setProducts(response.data);
    };

    const addItem = () => {
        if (tempItem.product_id && tempItem.quantity > 0) {
            setNewOrder({ ...newOrder, items: [...newOrder.items, tempItem] });
            setTempItem({ product_id: '', quantity: 0 });
        }
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        await api.post('/outbound/', newOrder);
        fetchOrders();
        setNewOrder({ order_id: '', customer_name: '', address: '', items: [] });
    };

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-3xl font-bold mb-4">Outbound Orders</h1>

            <div className="bg-white p-6 rounded shadow mb-6">
                <h2 className="text-xl font-bold mb-4">Create Outbound Order</h2>
                <div className="grid grid-cols-1 gap-2 mb-4">
                    <input type="text" placeholder="Order ID" className="border p-2 rounded" value={newOrder.order_id} onChange={(e) => setNewOrder({...newOrder, order_id: e.target.value})} />
                    <input type="text" placeholder="Customer Name" className="border p-2 rounded" value={newOrder.customer_name} onChange={(e) => setNewOrder({...newOrder, customer_name: e.target.value})} />
                    <input type="text" placeholder="Address" className="border p-2 rounded" value={newOrder.address} onChange={(e) => setNewOrder({...newOrder, address: e.target.value})} />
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
                        value={tempItem.quantity}
                        onChange={(e) => setTempItem({...tempItem, quantity: parseInt(e.target.value)})}
                    />
                    <button onClick={addItem} className="bg-purple-500 text-white p-2 rounded">Add Item</button>
                </div>

                <ul className="mb-4">
                    {newOrder.items.map((item, idx) => (
                        <li key={idx} className="text-sm text-gray-600">
                             Product ID: {item.product_id}, Qty: {item.quantity}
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
                            <span className="font-bold">{order.order_id}</span> - {order.customer_name} - {order.status}
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

export default Outbound;
