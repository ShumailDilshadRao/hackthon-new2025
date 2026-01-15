import React, { useState, useRef, useEffect } from 'react';
import { usePluginData } from '@docusaurus/useGlobalData';
import BrowserOnly from '@docusaurus/BrowserOnly';

const ChatBot = ({ textbookContent }) => {
  const [messages, setMessages] = useState([]);
  const [inputText, setInputText] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [selectedText, setSelectedText] = useState('');
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Function to handle text selection
  useEffect(() => {
    const handleSelection = () => {
      const selection = window.getSelection();
      if (selection.toString().trim() !== '') {
        setSelectedText(selection.toString().trim());
      }
    };

    document.addEventListener('mouseup', handleSelection);
    return () => {
      document.removeEventListener('mouseup', handleSelection);
    };
  }, []);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputText.trim() || isLoading) return;

    // Add user message to chat
    const userMessage = { id: Date.now(), text: inputText, sender: 'user' };
    setMessages(prev => [...prev, userMessage]);
    setInputText('');
    setIsLoading(true);

    try {
      // Prepare request data
      let requestData;
      if (selectedText) {
        // Query about selected text
        requestData = {
          selected_text: selectedText,
          query: inputText
        };
      } else {
        // General query
        requestData = {
          query_text: inputText
        };
      }

      // Make API call to backend
      const response = await fetch('http://localhost:8000/chat/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestData)
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // Add bot response to chat
      const botMessage = {
        id: Date.now() + 1,
        text: data.response_text,
        sender: 'bot',
        sources: data.source_documents
      };
      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error getting chat response:', error);
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your request. Please try again.',
        sender: 'bot'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      setSelectedText(''); // Clear selected text after query
    }
  };

  const handleAskAboutSelected = async () => {
    if (!selectedText || isLoading) return;

    // Add user message about selected text
    const userMessage = {
      id: Date.now(),
      text: `About: "${selectedText.substring(0, 50)}${selectedText.length > 50 ? '...' : ''}"`,
      sender: 'user',
      isAboutSelection: true
    };
    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Make API call to backend for selected text query
      const response = await fetch('http://localhost:8000/chat/query-selected-text', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          selected_text: selectedText,
          query: `Can you explain this part: "${selectedText}"`
        })
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // Add bot response to chat
      const botMessage = {
        id: Date.now() + 1,
        text: data.response_text,
        sender: 'bot',
        sources: data.source_documents
      };
      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error getting chat response for selected text:', error);
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your request about the selected text. Please try again.',
        sender: 'bot'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      setSelectedText(''); // Clear selected text after query
    }
  };

  return (
    <BrowserOnly fallback={<div>Loading chat interface...</div>}>
      {() => (
        <div className="chat-container">
          <div className="chat-header">
            <h3>Physical AI & Robotics Assistant</h3>
            {selectedText && (
              <div className="selected-text-preview">
                <p><strong>About selected text:</strong> "{selectedText.substring(0, 80)}{selectedText.length > 80 ? '...' : ''}"</p>
                <button onClick={handleAskAboutSelected} disabled={isLoading}>
                  {isLoading ? 'Asking...' : 'Ask about this'}
                </button>
              </div>
            )}
          </div>

          <div className="chat-messages">
            {messages.length === 0 ? (
              <div className="welcome-message">
                <p>Hello! I'm your Physical AI & Robotics assistant.</p>
                <p>You can ask me questions about the textbook content, or select text and click "Ask about this" to get explanations.</p>
              </div>
            ) : (
              messages.map((message) => (
                <div
                  key={message.id}
                  className={`message ${message.sender === 'user' ? 'user-message' : 'bot-message'}`}
                >
                  <div className="message-content">
                    {message.text}
                    {message.sources && message.sources.length > 0 && (
                      <div className="sources">
                        <small>Sources: {message.sources.slice(0, 3).join(', ')}</small>
                      </div>
                    )}
                  </div>
                </div>
              ))
            )}
            {isLoading && (
              <div className="message bot-message">
                <div className="message-content">
                  <em>Thinking...</em>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          <form onSubmit={handleSubmit} className="chat-input-form">
            <input
              type="text"
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              placeholder="Ask a question about Physical AI & Robotics..."
              ref={inputRef}
              disabled={isLoading}
            />
            <button type="submit" disabled={!inputText.trim() || isLoading}>
              {isLoading ? 'Sending...' : 'Send'}
            </button>
          </form>
        </div>
      )}
    </BrowserOnly>
  );
};

export default ChatBot;