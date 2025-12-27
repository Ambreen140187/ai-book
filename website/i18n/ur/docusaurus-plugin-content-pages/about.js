import React from 'react';
import Layout from '@theme/Layout';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import clsx from 'clsx';
import styles from './about.module.css';

function AboutHeader() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.aboutHeader)}>
      <div className="container">
        <h1 className="hero__title">AI-Native کتاب کے بارے میں</h1>
        <p className="hero__subtitle">
          ہماری کتاب مصنوعی ذہانت کے ساتھ بنائے گئے ایپلی کیشنز کے مستقبل کو تلاش کرتی ہے
        </p>
      </div>
    </header>
  );
}

function AboutFeatures() {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>AI-Native بنیادیں</h3>
              <p>
                AI-First ایپلی کیشنز کی بنیادیں سمجھیں جو AI کے مکمل فوائد کو حاصل کرنے کے لیے ڈیزائن کیے گئے ہیں۔
              </p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>RAG سسٹمز</h3>
              <p>
                معلومات کے جوابات فراہم کرنے والے RAG (Retrieval-Augmented Generation) سسٹمز کے بارے میں سیکھیں۔
              </p>
            </div>
          </div>
          <div className="col col--4">
            <div className="text--center padding-horiz--md">
              <h3>ذہین ایجنٹ</h3>
              <p>
                خودکار فیصلے کرنے والے اور کام کرنے والے AI ایجنٹس کے بارے میں معلومات حاصل کریں۔
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function AboutContent() {
  return (
    <section className="margin-vert--lg">
      <div className="container">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h2>ہمارا مشن</h2>
            <p>
              ہمارا مشن AI-Native ایپلی کیشنز کی تعمیر کے بارے میں سمجھ بڑھانا ہے۔
              ہم AI کے مکمل فوائد حاصل کرنے کے لیے ایپلی کیشنز کو کیسے ڈیزائن کرنا چاہیے،
              اس کا جائزہ لیتے ہیں۔
            </p>

            <h2>AI-Native کیا ہے؟</h2>
            <p>
              AI-Native وہ ایپلی کیشنز ہیں جو ابتداء سے AI کے ساتھ ڈیزائن کیے جاتے ہیں۔
              یہ وہ ایپلی کیشنز نہیں ہیں جن میں بعد میں AI شامل کیا گیا ہو۔
            </p>

            <h2>ہماری کتاب کا سلسلہ</h2>
            <ul>
              <li>باب 1: AI-Native ڈویلپمنٹ کی بنیادیں</li>
              <li>باب 2: AI انفراسٹرکچر اور ڈیپلومنٹ پیٹرن</li>
              <li>باب 3: مجموعہ-اعلیٰ تولید (RAG) سسٹمز</li>
              <li>باب 4: ذہین ایجنٹ سسٹمز</li>
              <li>باب 5: AI سسٹمز میں سیکیورٹی اور تصدیق</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}

export default function About() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <Layout
      title={`AI-Native کتاب کے بارے میں - ${siteConfig.title}`}
      description="AI-Native Book - AI-First Applications کے مستقبل کے بارے میں">
      <AboutHeader />
      <main>
        <AboutFeatures />
        <AboutContent />
      </main>
    </Layout>
  );
}