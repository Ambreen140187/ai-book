import React from 'react';
import clsx from 'clsx';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './index.module.css';
import LanguageToggle from '../../../src/components/LanguageToggle';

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
            کتاب پڑھیں - 5 منٹ ⏱️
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
              <h3>AI-Native کی بنیادیں</h3>
              <p>AI-First ایپلی کیشنز کی بنیادیں سمجھیں جو AI کے مکمل فوائد کو حاصل کرنے کے لیے ڈیزائن کیے گئے ہیں۔</p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>RAG سسٹمز</h3>
              <p>متعلقہ جوابات فراہم کرنے والے RAG (Retrieval-Augmented Generation) سسٹمز کے بارے میں سیکھیں۔</p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>ذہین ایجنٹ</h3>
              <p>خودکار فیصلے کرنے والے اور کام کرنے والے AI ایجنٹس کے بارے میں معلومات حاصل کریں۔</p>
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
    alert('پڑھنا شروع ہوا! اپنی پڑھائی کی کارروائی یہاں شامل کریں۔');
    // You could open a modal, start a reading view, etc.
  };

  return (
    <section className={clsx('hero hero--secondary', styles.chatbotSection)}>
      <div className="container">
        <div className="row">
          <div className="col col--6 col--offset-3 text--center">
            <h2>AI-Powered Q&A</h2>
            <p>
              کتاب کے مواد کے بارے میں سوالات پوچھیں اور ہمارے RAG سسٹم کی طرف سے فراہم کردہ معلوماتی جوابات حاصل کریں۔
              ہمارا تصدیق شدہ چیٹ بوٹ کتاب کے مواد کی بنیاد پر متعلقہ جوابات فراہم کرتا ہے۔
            </p>
            <div className={styles.buttons}>
              <button
                className="button button--primary button--lg"
                onClick={handleStartReading}>
                پڑھنا شروع کریں
              </button>
              <Link
                className="button button--secondary button--lg margin-left--sm"
                to="/contact">
                ہم سے رابطہ کریں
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
      title={`ہیلو ${siteConfig.title} سے`}
      description="AI-Native Book: AI-First Applications کے مستقبل کے بارے میں">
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