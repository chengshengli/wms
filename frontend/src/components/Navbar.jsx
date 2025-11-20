import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = () => {
    return (
        <nav className="bg-gray-800 p-4">
            <div className="container mx-auto flex justify-between items-center">
                <div className="text-white text-xl font-bold">Amazon Overseas WMS</div>
                <div className="space-x-4">
                    <Link to="/" className="text-gray-300 hover:text-white">Dashboard</Link>
                    <Link to="/products" className="text-gray-300 hover:text-white">Products</Link>
                    <Link to="/inbound" className="text-gray-300 hover:text-white">Inbound</Link>
                    <Link to="/outbound" className="text-gray-300 hover:text-white">Outbound</Link>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
