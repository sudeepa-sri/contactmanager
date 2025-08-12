// src/components/LandingPage.js
import React from 'react';
import { useNavigate } from 'react-router-dom';
import './LandingPage.css';

function LandingPage() {
    const navigate = useNavigate();

    return (
        <div className="landing-page">
            <header className="header">
                <div className="header-left">Contact Manager</div>
                <div className="header-right">
                    <button className="header-button" onClick={() => navigate('/login')}>Login</button>
                    <button className="header-button" onClick={() => navigate('/signup')}>Sign Up</button>
                </div>
            </header>
            <main className="welcome-section">
                <div className="welcome-content">
                    <h1>Welcome to Contact Manager</h1>
                    <p>"A Smarter Way to Manage Your Contacts – One Click at a Time."</p>
                </div>
                
            </main>
        </div>
    );
}

export default LandingPage;

