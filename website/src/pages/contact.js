import React from 'react';
import clsx from 'clsx';
import Layout from '@theme/Layout';
import styles from './contact.module.css';

function ContactHeader() {
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">Contact Us</h1>
        <p className="hero__subtitle">Get in touch regarding the AI-Native Book</p>
      </div>
    </header>
  );
}

export default function Contact() {
  return (
    <Layout title="Contact" description="Contact information for the AI-Native Book">
      <ContactHeader />
      <main>
        <section className={styles.contactSection}>
          <div className="container">
            <div className="row">
              <div className="col col--8 col--offset-2">
                <h2>Contact Information</h2>
                <p>
                  Have questions about the AI-Native Book? Interested in learning more about AI-native
                  development? We'd love to hear from you!
                </p>

                <h3>General Inquiries</h3>
                <p>
                  For questions about the content, technical issues, or feedback about the book,
                  please reach out to us at:
                </p>
                <ul>
                  <li>Email: contact@ai-native-book.com</li>
                  <li>GitHub: <a href="https://github.com/your-username/ai-native-book">AI-Native Book Repository</a></li>
                </ul>

                <h3>Frequently Asked Questions</h3>
                <div className={styles.faqItem}>
                  <h4>How often is the content updated?</h4>
                  <p>
                    The content is updated regularly to reflect the latest developments in AI technology
                    and best practices. We aim to keep the information current and relevant.
                  </p>
                </div>

                <div className={styles.faqItem}>
                  <h4>Is the book suitable for beginners?</h4>
                  <p>
                    The book is designed to be accessible to developers with different levels of
                    experience. We start with fundamental concepts and gradually progress to more
                    advanced topics.
                  </p>
                </div>

                <div className={styles.faqItem}>
                  <h4>Can I contribute to the book?</h4>
                  <p>
                    Absolutely! We welcome contributions from the community. Please check our GitHub
                    repository for contribution guidelines.
                  </p>
                </div>

                <h3>Contact Form</h3>
                <form className={styles.contactForm}>
                  <div className={styles.formGroup}>
                    <label htmlFor="name">Name</label>
                    <input type="text" id="name" name="name" required />
                  </div>

                  <div className={styles.formGroup}>
                    <label htmlFor="email">Email</label>
                    <input type="email" id="email" name="email" required />
                  </div>

                  <div className={styles.formGroup}>
                    <label htmlFor="subject">Subject</label>
                    <input type="text" id="subject" name="subject" required />
                  </div>

                  <div className={styles.formGroup}>
                    <label htmlFor="message">Message</label>
                    <textarea id="message" name="message" rows="5" required></textarea>
                  </div>

                  <button type="submit" className={styles.button}>
                    Send Message
                  </button>
                </form>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}