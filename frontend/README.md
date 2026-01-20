# Sahaayak AI - Frontend

React-based web interface for Sahaayak AI.

## Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── App.js              # Main app component
│   ├── App.css
│   ├── index.js            # Entry point
│   ├── index.css
│   └── components/
│       ├── ChatInterface.js
│       ├── ChatInterface.css
│       ├── ExplanationPanel.js
│       ├── ExplanationPanel.css
│       ├── Header.js
│       └── Header.css
└── package.json
```

## Features

- Real-time chat interface
- AI analysis display panel
- Pause & Reflect feature
- Responsive design
- Modern UI with gradient themes

## Running

```bash
npm install
npm start
```

App runs on `http://localhost:3000` by default.

## Building for Production

```bash
npm run build
```

Build files will be in the `build/` directory.
