import React from 'react';
import { LanguageProvider } from '../../../src/contexts/LanguageContext';
import { AuthProvider } from '../../../src/contexts/AuthContext';
import UrduFooter from '../../../src/components/UrduFooter';

export default function Root({ children }) {
  return (
    <AuthProvider>
      <LanguageProvider>
        {children}
        <UrduFooter />
      </LanguageProvider>
    </AuthProvider>
  );
}