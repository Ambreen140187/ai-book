import React from 'react';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';

// Custom Head component to add performance optimizations
const Head = () => {
  const location = useLocation();
  const {siteConfig} = useDocusaurusContext();

  // Preconnect to external domains for better performance
  const shouldPreconnect = !location.pathname.includes('/blog'); // Skip on blog for now

  return (
    <>
      {/* Performance optimizations */}
      {shouldPreconnect && (
        <>
          <link rel="preconnect" href="https://fonts.googleapis.com" />
          <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        </>
      )}

      {/* Resource hints for critical resources */}
      <link rel="dns-prefetch" href="https://fonts.googleapis.com" />
      <link rel="dns-prefetch" href="https://fonts.gstatic.com" />

      {/* Optimize font loading */}
      <link rel="preload" href="https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;600;700;800;900&family=Noto+Sans+Arabic:wght@100;200;300;400;500;600;700;800;900&display=swap" as="style" onLoad="this.onload=null;this.rel='stylesheet'" />

      {/* Prefetch next page resources if available */}
      <link rel="prefetch" href="/docs/intro" as="document" />

      {/* Optimize for Core Web Vitals */}
      <meta name="theme-color" content="#667eea" />

      {/* Accessibility and SEO optimizations */}
      <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
    </>
  );
};

export default Head;