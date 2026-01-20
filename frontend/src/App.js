import React, { useState, useRef, useEffect } from 'react';
import './App.css';
import ChatInterface from './components/ChatInterface';
import Header from './components/Header';
import ExplanationPanel from './components/ExplanationPanel';

function App() {
  const [language, setLanguage] = useState(() => {
    return localStorage.getItem('sahaayak_language') || 'en';
  });
  const [sessionId] = useState(() => {
    const existing = localStorage.getItem('sahaayak_session_id');
    if (existing) return existing;
    const sid = `sess_${Math.random().toString(16).slice(2)}_${Date.now()}`;
    localStorage.setItem('sahaayak_session_id', sid);
    return sid;
  });

  const [messages, setMessages] = useState([
    {
      text: "Hello! I'm Sahaayak AI, your peace-focused digital assistant. I'm here to help you navigate online spaces safely and support your emotional well-being. How can I assist you today?",
      sender: 'bot',
      timestamp: new Date()
    }
  ]);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [showPauseReflect, setShowPauseReflect] = useState(false);
  const [pendingMessage, setPendingMessage] = useState(null);

  useEffect(() => {
    localStorage.setItem('sahaayak_language', language);
  }, [language]);

  const handleSendMessage = async (messageText) => {
    // Add user message
    const userMessage = {
      text: messageText,
      sender: 'user',
      timestamp: new Date()
    };
    
    setMessages(prev => [...prev, userMessage]);
    setIsAnalyzing(true);
    setAnalysisResult(null);

    try {
      const response = await fetch('/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: messageText, session_id: sessionId, language }),
      });

      const data = await response.json();

      if (data.success) {
        // Check if Pause & Reflect is needed
        if (data.needs_pause) {
          setPendingMessage(messageText);
          setShowPauseReflect(true);
          setAnalysisResult(data);
          setIsAnalyzing(false);
          return;
        }

        // Add bot response
        const botMessage = {
          text: data.response,
          sender: 'bot',
          timestamp: new Date(),
          analysis: data
        };
        
        setMessages(prev => [...prev, botMessage]);
        setAnalysisResult(data);
      } else {
        throw new Error(data.error || 'Failed to analyze message');
      }
    } catch (error) {
      const errorMessage = {
        text: "I apologize, but I encountered an error processing your message. Please try again.",
        sender: 'bot',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handlePauseReflectConfirm = () => {
    // User confirmed sending despite warning
    if (pendingMessage) {
      const botMessage = {
        text: analysisResult.response,
        sender: 'bot',
        timestamp: new Date(),
        analysis: analysisResult
      };
      setMessages(prev => [...prev, botMessage]);
    }
    setShowPauseReflect(false);
    setPendingMessage(null);
  };

  const handlePauseReflectCancel = async () => {
    // User wants to rephrase
    if (pendingMessage) {
      try {
        const response = await fetch('/api/peaceful-rephrase', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ message: pendingMessage }),
        });

        const data = await response.json();
        
        if (data.success) {
          const suggestionMessage = {
            text: `Here's a more peaceful way to express yourself: "${data.suggested}"\n\nReason: ${data.reason}`,
            sender: 'bot',
            timestamp: new Date()
          };
          setMessages(prev => [...prev, suggestionMessage]);
        }
      } catch (error) {
        console.error('Error getting rephrasing suggestion:', error);
      }
    }
    setShowPauseReflect(false);
    setPendingMessage(null);
  };

  return (
    <div className="App">
      <Header language={language} setLanguage={setLanguage} />
      <div className="app-container">
        <ChatInterface
          messages={messages}
          onSendMessage={handleSendMessage}
          isAnalyzing={isAnalyzing}
        />
        <ExplanationPanel
          analysisResult={analysisResult}
          showPauseReflect={showPauseReflect}
          onConfirm={handlePauseReflectConfirm}
          onCancel={handlePauseReflectCancel}
          pendingMessage={pendingMessage}
          language={language}
        />
      </div>
    </div>
  );
}

export default App;
