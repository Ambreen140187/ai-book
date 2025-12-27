import React, { useState, useEffect } from 'react';
import Layout from '@theme/Layout';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Link from '@docusaurus/Link';
import styles from './book.module.css';

function BookLayout({ children, metadata }) {
  const [progress, setProgress] = useState(0);

  // Calculate reading progress (simplified for demo)
  useEffect(() => {
    // Only run in browser environment
    if (typeof window !== 'undefined') {
      const calculateProgress = () => {
        const scrollTop = window.scrollY;
        const windowHeight = window.innerHeight;
        const docHeight = document.documentElement.scrollHeight;
        const progress = (scrollTop / (docHeight - windowHeight)) * 100;
        setProgress(Math.min(100, Math.max(0, progress)));
      };

      window.addEventListener('scroll', calculateProgress);
      calculateProgress(); // Initial calculation

      return () => window.removeEventListener('scroll', calculateProgress);
    }
  }, []);

  return (
    <Layout title="AI-Native Book" description="Complete AI-Native Book with Table of Contents and Progress Tracking">
      <div className={styles.bookContainer}>
        <div className={styles.chapterProgress}>
          <div
            className={styles.chapterProgressBar}
            style={{ width: `${progress}%` }}
          ></div>
        </div>

        <div className={styles.bookLayout}>
          <div className={styles.toc}>
            <h3>Table of Contents</h3>
            <ul>
              <li><Link to="/docs/intro" activeClassName={styles.activeLink}>Introduction</Link></li>
              <li><Link to="/docs/ch1" activeClassName={styles.activeLink}>Chapter 1: Foundations of AI-Native Development</Link></li>
              <li><Link to="/docs/ch2" activeClassName={styles.activeLink}>Chapter 2: AI Infrastructure and Deployment Patterns</Link></li>
              <li><Link to="/docs/ch3" activeClassName={styles.activeLink}>Chapter 3: Retrieval-Augmented Generation (RAG) Systems</Link></li>
              <li><Link to="/docs/ch4" activeClassName={styles.activeLink}>Chapter 4: Intelligent Agent Systems</Link></li>
              <li><Link to="/docs/ch5" activeClassName={styles.activeLink}>Chapter 5: Security and Authentication in AI Systems</Link></li>
              <li><Link to="/docs/glossary" activeClassName={styles.activeLink}>Glossary</Link></li>
            </ul>
          </div>

          <main className={styles.bookContent}>
            {children}
          </main>
        </div>
      </div>
    </Layout>
  );
}

// This page is just a wrapper that will be used to wrap book content
export default function BookPage() {
  const { siteConfig } = useDocusaurusContext();

  return (
    <BookLayout>
      <div className={styles.bookIntro}>
        <h1>Welcome to the AI-Native Book</h1>
        <p>Use the Table of Contents to navigate through the book chapters.</p>
        <p>Scroll to track your reading progress.</p>
      </div>
    </BookLayout>
  );
}