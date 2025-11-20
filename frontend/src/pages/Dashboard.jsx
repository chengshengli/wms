import React from 'react';

const Dashboard = () => {
    return (
        <div className="container mx-auto p-4">
            <h1 className="text-3xl font-bold mb-4">Dashboard</h1>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-white p-6 rounded shadow">
                    <h2 className="text-xl font-bold mb-2">Inventory Status</h2>
                    <p className="text-gray-700">Manage your stock levels.</p>
                </div>
                <div className="bg-white p-6 rounded shadow">
                    <h2 className="text-xl font-bold mb-2">Inbound Orders</h2>
                    <p className="text-gray-700">Track incoming shipments.</p>
                </div>
                <div className="bg-white p-6 rounded shadow">
                    <h2 className="text-xl font-bold mb-2">Outbound Orders</h2>
                    <p className="text-gray-700">Process customer orders.</p>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
