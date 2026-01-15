import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            Read Textbook
          </Link>
        </div>
      </div>
    </header>
  );
}

export default function Home() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Physical AI & Humanoid Robotics Textbook with integrated RAG chatbot">
      <HomepageHeader />
      <main>
        <section className={styles.features}>
          <div className="container">
            <div className="row">
              <div className="col col--4">
                <h3>Embodied Intelligence</h3>
                <p>Learn about intelligence emerging from physical embodiment and sensorimotor loops.</p>
              </div>
              <div className="col col--4">
                <h3>Simulation-to-Real Transfer</h3>
                <p>Explore high-fidelity simulation techniques and domain randomization.</p>
              </div>
              <div className="col col--4">
                <h3>Humanoid Control Systems</h3>
                <p>Understand hierarchical control architectures for humanoid robots.</p>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}