import React, { useState, useEffect } from 'react';
import Layout from '@theme/Layout';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Link from '@docusaurus/Link';
import clsx from 'clsx';
import styles from './book.module.css';

function BookLayout({ children, metadata }) {
  const [progress, setProgress] = useState(0);

  // Calculate reading progress (simplified for demo)
  useEffect(() => {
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
  }, []);

  return (
    <Layout title="AI-Native کتاب" description="کتاب کی مکمل تفصیل کے ساتھ مواد کی میزبانی اور پیشرفت کی نگرانی">
      <div className={styles.bookContainer}>
        <div className={styles.chapterProgress}>
          <div
            className={styles.chapterProgressBar}
            style={{ width: `${progress}%` }}
          ></div>
        </div>

        <div className={styles.bookLayout}>
          <div className={styles.toc}>
            <h3>فہرست</h3>
            <ul>
              <li><Link to="/ur/docs/intro" activeClassName={styles.activeLink}>تعارف</Link></li>
              <li><Link to="/ur/docs/ch1" activeClassName={styles.activeLink}>باب 1: مصنوعی ذہانت نیٹیو ڈویلپمنٹ کی بنیادیں</Link></li>
              <li><Link to="/ur/docs/ch2" activeClassName={styles.activeLink}>باب 2: مصنوعی ذہانت انفراسٹرکچر اور ڈیپلومنٹ پیٹرن</Link></li>
              <li><Link to="/ur/docs/ch3" activeClassName={styles.activeLink}>باب 3: مجموعہ-اعلیٰ تولید سسٹمز</Link></li>
              <li><Link to="/ur/docs/ch4" activeClassName={styles.activeLink}>باب 4: ذہین ایجنٹ سسٹمز</Link></li>
              <li><Link to="/ur/docs/ch5" activeClassName={styles.activeLink}>باب 5: مصنوعی ذہانت سسٹمز میں سیکیورٹی اور تصدیق</Link></li>
              <li><Link to="/ur/docs/glossary" activeClassName={styles.activeLink}>لغت</Link></li>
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
        <h1>AI-Native کتاب میں خوش آمدید</h1>
        <p>کتاب کے ابواب کو نیویگیٹ کرنے کے لیے فہرست استعمال کریں۔</p>
        <p>اپنی پڑھائی کی پیشرفت ٹریک کرنے کے لیے سکرول کریں۔</p>
      </div>
    </BookLayout>
  );
}