import Link from 'next/link';
import Navigation from '@/components/layout/Navigation';
import styles from '@/styles/Home.module.css';

export default function Home() {
  return (
    <>
      <Navigation />
      <main className={styles.container}>
        {/* Hero Section - Modern Gradient Design */}
        <section className={styles.hero}>
          <div className={styles.heroBackground}>
            <div className={styles.gradientOrb1}></div>
            <div className={styles.gradientOrb2}></div>
            <div className={styles.gradientOrb3}></div>
          </div>

          <div className={styles.heroContent}>
            <div className={styles.badge}>
              <span className={styles.badgeDot}>●</span>
              <span>AI-Powered Support</span>
            </div>

            <h1 className={styles.heroTitle}>
              Customer Success
              <br />
              <span className={styles.gradientText}>Reimagined</span>
              <br />
              with AI
            </h1>

            <p className={styles.heroDescription}>
              Experience instant, intelligent support across email, WhatsApp, and web.
              Our AI agent works 24/7, understands context, and delivers human-like responses
              in seconds—not hours.
            </p>

            <div className={styles.heroButtons}>
              <Link href="/support" className={styles.primaryButton}>
                <span>Start Conversation</span>
                <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                  <path d="M7.5 15L12.5 10L7.5 5" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
                </svg>
              </Link>
              <Link href="/dashboard" className={styles.secondaryButton}>
                <span>View Dashboard</span>
              </Link>
            </div>

            {/* Live Stats */}
            <div className={styles.liveStats}>
              <div className={styles.statItem}>
                <div className={styles.statValue}>
                  <span className={styles.pulse}>●</span> 3
                </div>
                <div className={styles.statLabel}>Active Channels</div>
              </div>
              <div className={styles.statDivider}></div>
              <div className={styles.statItem}>
                <div className={styles.statValue}>&lt;3s</div>
                <div className={styles.statLabel}>Avg Response</div>
              </div>
              <div className={styles.statDivider}></div>
              <div className={styles.statItem}>
                <div className={styles.statValue}>24/7</div>
                <div className={styles.statLabel}>Always Online</div>
              </div>
            </div>
          </div>
        </section>

        {/* Features Grid - Modern Cards */}
        <section className={styles.features}>
          <div className={styles.sectionHeader}>
            <span className={styles.sectionBadge}>How It Works</span>
            <h2 className={styles.sectionTitle}>
              Multi-Channel Intelligence
            </h2>
            <p className={styles.sectionDescription}>
              One AI agent, three powerful channels. Seamless support wherever your customers are.
            </p>
          </div>

          <div className={styles.featureGrid}>
            <div className={styles.featureCard}>
              <div className={styles.featureIconWrapper}>
                <div className={styles.featureIcon}>📧</div>
                <div className={styles.featureGlow}></div>
              </div>
              <h3 className={styles.featureTitle}>Email Support</h3>
              <p className={styles.featureDescription}>
                Gmail integration with OAuth2. Professional, context-aware responses
                with automatic threading and smart categorization.
              </p>
              <div className={styles.featureStatus}>
                <span className={styles.statusDot}></span>
                <span>Fully Operational</span>
              </div>
            </div>

            <div className={styles.featureCard}>
              <div className={styles.featureIconWrapper}>
                <div className={styles.featureIcon}>💬</div>
                <div className={styles.featureGlow}></div>
              </div>
              <h3 className={styles.featureTitle}>WhatsApp Chat</h3>
              <p className={styles.featureDescription}>
                Twilio-powered messaging. Instant, conversational responses
                optimized for mobile with real-time delivery.
              </p>
              <div className={styles.featureStatus}>
                <span className={styles.statusDot}></span>
                <span>Ready to Deploy</span>
              </div>
            </div>

            <div className={styles.featureCard}>
              <div className={styles.featureIconWrapper}>
                <div className={styles.featureIcon}>🌐</div>
                <div className={styles.featureGlow}></div>
              </div>
              <h3 className={styles.featureTitle}>Web Portal</h3>
              <p className={styles.featureDescription}>
                Smart ticket generation with instant AI resolution.
                Track status, view history, and get answers in real-time.
              </p>
              <div className={styles.featureStatus}>
                <span className={styles.statusDot}></span>
                <span>Fully Operational</span>
              </div>
            </div>
          </div>
        </section>

        {/* Tech Stack Section */}
        <section className={styles.techStack}>
          <div className={styles.techStackContent}>
            <div className={styles.techStackLeft}>
              <span className={styles.sectionBadge}>Technology</span>
              <h2 className={styles.sectionTitle}>
                Built with
                <br />
                <span className={styles.gradientText}>Modern Stack</span>
              </h2>
              <p className={styles.sectionDescription}>
                Production-ready architecture powered by industry-leading technologies
                and AI models.
              </p>
            </div>

            <div className={styles.techStackRight}>
              <div className={styles.techItem}>
                <div className={styles.techIcon}>🤖</div>
                <div className={styles.techInfo}>
                  <div className={styles.techName}>OpenRouter GPT-3.5</div>
                  <div className={styles.techDesc}>AI Engine</div>
                </div>
              </div>
              <div className={styles.techItem}>
                <div className={styles.techIcon}>🗄️</div>
                <div className={styles.techInfo}>
                  <div className={styles.techName}>PostgreSQL</div>
                  <div className={styles.techDesc}>Custom CRM</div>
                </div>
              </div>
              <div className={styles.techItem}>
                <div className={styles.techIcon}>⚡</div>
                <div className={styles.techInfo}>
                  <div className={styles.techName}>FastAPI + Next.js</div>
                  <div className={styles.techDesc}>Backend + Frontend</div>
                </div>
              </div>
              <div className={styles.techItem}>
                <div className={styles.techIcon}>🔐</div>
                <div className={styles.techInfo}>
                  <div className={styles.techName}>OAuth2 + Webhooks</div>
                  <div className={styles.techDesc}>Secure Integration</div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* CTA Section */}
        <section className={styles.cta}>
          <div className={styles.ctaCard}>
            <h2 className={styles.ctaTitle}>
              Ready to experience AI-powered support?
            </h2>
            <p className={styles.ctaDescription}>
              Get instant answers to your questions. No waiting, no hassle.
            </p>
            <div className={styles.ctaButtons}>
              <Link href="/support" className={styles.ctaPrimary}>
                Get Support Now
              </Link>
              <Link href="/track" className={styles.ctaSecondary}>
                Track Ticket
              </Link>
            </div>
          </div>
        </section>
      </main>
    </>
  );
}

