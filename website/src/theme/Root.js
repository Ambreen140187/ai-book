import React from 'react';
import { AuthProvider } from '../contexts/AuthContext';
import { GlossaryProvider } from '../components/GlossaryContext';
import { LanguageProvider } from '../contexts/LanguageContext';
import ChatbotWidget from '../components/ChatbotWidget';

// Default implementation, that you can customize
function Root({ children }) {
  return (
    <GlossaryProvider>
      <AuthProvider>
        <LanguageProvider>
          {children}
          <ChatbotWidget />
        </LanguageProvider>
      </AuthProvider>
    </GlossaryProvider>
  );
}

export default Root;