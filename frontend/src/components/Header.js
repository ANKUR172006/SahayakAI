import React from 'react';
import './Header.css';

const Header = ({ language, setLanguage }) => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo-section">
          <h1 className="logo">🕊️ Sahaayak AI</h1>
          <p className="tagline">Create for Peace</p>
        </div>
        <div className="header-info">
          <p className="subtitle">Your intelligent assistant for emotional well-being & cyber safety</p>
          <div className="lang-row">
            <label className="lang-label">Language:</label>
            <select
              className="lang-select"
              value={language || 'en'}
              onChange={(e) => setLanguage(e.target.value)}
            >
              <option value="en">English</option>
              <option value="hi">हिन्दी (PoC)</option>
            </select>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
