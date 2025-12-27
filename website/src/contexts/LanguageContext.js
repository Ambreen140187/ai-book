import React, { createContext, useContext, useState, useEffect } from 'react';

const LanguageContext = createContext();

export const useLanguage = () => {
  const context = useContext(LanguageContext);
  if (!context) {
    throw new Error('useLanguage must be used within a LanguageProvider');
  }
  return context;
};

export const LanguageProvider = ({ children }) => {
  const [currentLanguage, setCurrentLanguage] = useState('en');

  // Check for user's preferred language in localStorage or URL
  useEffect(() => {
    // Check if we're in a browser environment
    if (typeof window !== 'undefined') {
      const langFromUrl = window.location.pathname.split('/')[1];

      // If URL path starts with 'ur', set to Urdu
      if (langFromUrl === 'ur') {
        setCurrentLanguage('ur');
        document.documentElement.setAttribute('dir', 'rtl');
        document.documentElement.setAttribute('lang', 'ur');
      } else {
        // Check localStorage for saved language
        const savedLanguage = localStorage.getItem('preferredLanguage');

        // Only switch to Urdu if saved language is exactly 'ur'
        if (savedLanguage === 'ur') {
          setCurrentLanguage('ur');
          document.documentElement.setAttribute('dir', 'rtl');
          document.documentElement.setAttribute('lang', 'ur');
        } else {
          // Default to English in all other cases
          setCurrentLanguage('en');
          document.documentElement.setAttribute('dir', 'ltr');
          document.documentElement.setAttribute('lang', 'en');
        }
      }
    }
  }, []);

  const updateLanguage = (lang) => {
    if (lang === currentLanguage) return;

    // Check if we're in a browser environment before using browser APIs
    if (typeof window !== 'undefined' && typeof localStorage !== 'undefined') {
      localStorage.setItem('preferredLanguage', lang);

      // Update document direction for RTL languages
      if (lang === 'ur') {
        document.documentElement.setAttribute('dir', 'rtl');
        document.documentElement.setAttribute('lang', 'ur');
      } else {
        document.documentElement.setAttribute('dir', 'ltr');
        document.documentElement.setAttribute('lang', 'en');
      }

      // Update state
      setCurrentLanguage(lang);
    } else {
      // In SSR, just update the state
      setCurrentLanguage(lang);
    }
  };

  const value = {
    currentLanguage,
    updateLanguage
  };

  return (
    <LanguageContext.Provider value={value}>
      {children}
    </LanguageContext.Provider>
  );
};