import React, { useState } from 'react';
import Layout from '@theme/Layout';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import clsx from 'clsx';
import styles from './contact.module.css';

function ContactHeader() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.contactHeader)}>
      <div className="container">
        <h1 className="hero__title">ہم سے رابطہ کریں</h1>
        <p className="hero__subtitle">
          AI-Native کتاب کے بارے میں مزید معلومات کے لیے ہم سے رابطہ کریں
        </p>
      </div>
    </header>
  );
}

function ContactForm() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    message: ''
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitSuccess, setSubmitSuccess] = useState(false);
  const [submitError, setSubmitError] = useState('');

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    setSubmitError('');

    // Simulate form submission
    try {
      // In a real implementation, you would send the form data to a backend
      await new Promise(resolve => setTimeout(resolve, 1000));

      // Reset form
      setFormData({ name: '', email: '', message: '' });
      setSubmitSuccess(true);

      // Reset success message after 5 seconds
      setTimeout(() => setSubmitSuccess(false), 5000);
    } catch (error) {
      setSubmitError('رابطہ کرنے میں ناکامی ہوئی۔ براہ کرم دوبارہ کوشش کریں۔');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className={styles.contactFormContainer}>
      <form onSubmit={handleSubmit} className={styles.contactForm}>
        {submitSuccess && (
          <div className={clsx('alert alert--success', styles.successAlert)}>
            آپ کا پیغام کامیابی سے بھیج دیا گیا! ہم جلد از جلد آپ سے رابطہ کریں گے۔
          </div>
        )}

        {submitError && (
          <div className={clsx('alert alert--error', styles.errorAlert)}>
            {submitError}
          </div>
        )}

        <div className="row">
          <div className="col col--6">
            <div className="form-group">
              <label htmlFor="name">نام</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
                className="form-control"
                placeholder="آپ کا نام"
              />
            </div>
          </div>
          <div className="col col--6">
            <div className="form-group">
              <label htmlFor="email">ای میل</label>
              <input
                type="email"
                id="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
                className="form-control"
                placeholder="آپ کا ای میل"
              />
            </div>
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="message">پیغام</label>
          <textarea
            id="message"
            name="message"
            rows="5"
            value={formData.message}
            onChange={handleChange}
            required
            className="form-control"
            placeholder="آپ کا پیغام..."
          ></textarea>
        </div>

        <button
          type="submit"
          disabled={isSubmitting}
          className={clsx('button button--primary button--lg', styles.submitButton)}
        >
          {isSubmitting ? 'بھیج رہا ہے...' : 'پیغام بھیجیں'}
        </button>
      </form>
    </div>
  );
}

function ContactInfo() {
  return (
    <section className={styles.contactInfo}>
      <div className="container">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h2>ہم سے رابطہ کریں</h2>
            <p>
              AI-Native کتاب کے بارے میں کوئی سوال ہو یا آپ کو تعاون کی ضرورت ہو،
              براہ کرم ہم سے رابطہ کریں۔ ہم آپ کے سوالات کے جواب دینے اور آپ کی مدد کرنے کے لیے تیار ہیں۔
            </p>

            <div className="row margin-vert--lg">
              <div className="col col--4">
                <h3>ای میل</h3>
                <p>contact@ai-native-book.com</p>
              </div>
              <div className="col col--4">
                <h3>ایڈریس</h3>
                <p>کراچی، پاکستان</p>
              </div>
              <div className="col col--4">
                <h3>وقت کار</h3>
                <p>ہر روز 9AM - 5PM</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default function Contact() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <Layout
      title={`ہم سے رابطہ کریں - ${siteConfig.title}`}
      description="AI-Native Book - AI-First Applications کے مستقبل کے بارے میں">
      <ContactHeader />
      <main>
        <ContactInfo />
        <ContactForm />
      </main>
    </Layout>
  );
}