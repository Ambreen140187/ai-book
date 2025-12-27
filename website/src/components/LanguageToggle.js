import React from 'react';
import { useLanguage } from '../contexts/LanguageContext';
import Link from '@docusaurus/Link';
import { useLocation } from '@docusaurus/router';

const LanguageToggle = () => {
  const { currentLanguage } = useLanguage();
  const location = useLocation();

  // Function to get the appropriate path for the target language
  const getLanguagePath = (targetLang) => {
    const currentPath = location.pathname;
    const isCurrentlyUrdu = currentPath.startsWith('/ur/');

    if (targetLang === 'ur' && !isCurrentlyUrdu) {
      // Switch to Urdu version of the page
      return `/ur${currentPath === '/' ? '/' : currentPath}`;
    } else if (targetLang === 'en' && isCurrentlyUrdu) {
      // Switch to English version of the page (remove '/ur' prefix)
      return currentPath.replace(/^\/ur/, '') || '/';
    }
    return currentPath; // Return current path if no change needed
  };

  return (
    <div className="language-toggle">
      <Link
        to={getLanguagePath('en')}
        className={`language-button ${currentLanguage === 'en' ? 'active' : ''}`}
        aria-label="Switch to English"
      >
        English
      </Link>
      <span className="language-separator"> | </span>
      <Link
        to={getLanguagePath('ur')}
        className={`language-button ${currentLanguage === 'ur' ? 'active' : ''}`}
        aria-label="Switch to Urdu"
      >
        اردو
      </Link>
    </div>
  );
};

export default LanguageToggle;