import React from 'react';
import clsx from 'clsx';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './index.module.css';
import LanguageToggle from '../components/LanguageToggle';

function Hero() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">{siteConfig.title}</h1>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            Read the Book - 5 min ⏱️
          </Link>
        </div>
      </div>
    </header>
  );
}

function BookPreview() {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>AI-Native Foundations</h3>
              <p>Understand the core principles of building applications that are fundamentally designed around AI capabilities.</p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>RAG Systems</h3>
              <p>Learn how to build Retrieval-Augmented Generation systems that provide accurate, contextually relevant responses.</p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>Intelligent Agents</h3>
              <p>Discover how to create autonomous agents that can reason, plan, and make decisions.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function ChatbotCTA() {
  const handleStartReading = () => {
    // Add your reading functionality here
    alert('Reading started! Add your reading functionality here.');
    // You could open a modal, start a reading view, etc.
  };

  return (
    <section className={clsx('hero hero--secondary', styles.chatbotSection)}>
      <div className="container">
        <div className="row">
          <div className="col col--6 col--offset-3 text--center">
            <h2>AI-Powered Q&A</h2>
            <p>
              Ask questions about the book content and get answers powered by our RAG system.
              Our authenticated chatbot provides contextually relevant responses based on the book content.
            </p>
            <div className={styles.buttons}>
              <button
                className="button button--primary button--lg"
                onClick={handleStartReading}>
                Start Reading
              </button>
              <Link
                className="button button--secondary button--lg margin-left--sm"
                to="/contact">
                Contact Us
              </Link>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default function Home() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="AI-Native Book: Exploring the Future of AI-First Applications">
      <Hero />
      <main>
        <BookPreview />
        <ChatbotCTA />
      </main>
      <div className={styles.languageToggle}>
        <LanguageToggle />
      </div>
    </Layout>
  );
}
