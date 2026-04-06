import Navigation from '@/components/layout/Navigation';
import SupportForm from '@/components/SupportForm';
import styles from './Support.module.css';

export default function SupportPage() {
  return (
    <>
      <Navigation />
      <main className={styles.container}>
        {/* Background Effects */}
        <div className={styles.background}>
          <div className={styles.gradientOrb1}></div>
          <div className={styles.gradientOrb2}></div>
        </div>

        {/* Page Header */}
        <div className={styles.header}>
          <div className={styles.badge}>
            <span className={styles.badgeDot}>●</span>
            <span>AI-Powered Support</span>
          </div>
          <h1 className={styles.title}>
            Get <span className={styles.gradientText}>Instant Help</span>
          </h1>
          <p className={styles.description}>
            Our AI agent will analyze your request and provide immediate assistance.
            Average response time: &lt;3 seconds.
          </p>
        </div>

        {/* Support Form */}
        <SupportForm />

        {/* Features */}
        <div className={styles.features}>
          <div className={styles.featureItem}>
            <div className={styles.featureIcon}>⚡</div>
            <div className={styles.featureText}>
              <div className={styles.featureTitle}>Instant Response</div>
              <div className={styles.featureDesc}>AI-powered replies in seconds</div>
            </div>
          </div>
          <div className={styles.featureItem}>
            <div className={styles.featureIcon}>🔒</div>
            <div className={styles.featureText}>
              <div className={styles.featureTitle}>Secure & Private</div>
              <div className={styles.featureDesc}>Your data is encrypted</div>
            </div>
          </div>
          <div className={styles.featureItem}>
            <div className={styles.featureIcon}>📧</div>
            <div className={styles.featureText}>
              <div className={styles.featureTitle}>Email Confirmation</div>
              <div className={styles.featureDesc}>Automatic ticket tracking</div>
            </div>
          </div>
        </div>
      </main>
    </>
  );
}
