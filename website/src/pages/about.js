
import clsx from 'clsx';
import Layout from '@theme/Layout';
import styles from './about.module.css';

function AboutHeader() {
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">Ambreen Asif </h1>
        <p className="hero__subtitle">Learn about the vision behind the AI-Native Book</p>
      </div>
    </header>
  );
}

export default function About() {
  return (
    <Layout title="About" description="About the AI-Native Book and its author">
      <AboutHeader />
      <main>
        <section className={styles.aboutSection}>
          <div className="container">
            <div className="row">
              <div className="col col--8 col--offset-2">
                <h2>Author Bio</h2>
                <p>
                  The author of this AI-Native Book is a seasoned technology professional with extensive
                  experience in artificial intelligence, machine learning, and modern web development.
                  With a passion for democratizing AI knowledge, they have dedicated their career to
                  making complex AI concepts accessible to a broader audience.
                </p>

                <h2>Vision</h2>
                <p>
                  The vision behind this book is to provide a comprehensive guide to building AI-native
                  applications that leverage the latest advances in artificial intelligence, RAG systems,
                  and intelligent agents. We believe that the future of software development lies in
                  creating applications that are fundamentally designed around AI capabilities from the
                  ground up, rather than simply adding AI as an afterthought.
                </p>

                <h2>Our Mission</h2>
                <p>
                  Our mission is to educate developers, entrepreneurs, and technology leaders about the
                  principles and practices of AI-native development. Through this book, we aim to provide
                  practical knowledge, real-world examples, and proven strategies for building the next
                  generation of intelligent applications.
                </p>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}