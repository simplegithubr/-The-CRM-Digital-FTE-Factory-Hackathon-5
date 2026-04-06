'use client';

import { useState } from 'react';
import Navigation from '@/components/layout/Navigation';
import styles from './Track.module.css';

export default function TrackPage() {
  const [ticketNumber, setTicketNumber] = useState('');
  const [ticket, setTicket] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!ticketNumber.trim()) {
      setError('Please enter a ticket number');
      return;
    }

    setLoading(true);
    setError('');
    setTicket(null);

    try {
      // Mock ticket data for demo
      // In production, this would call the backend API
      setTimeout(() => {
        setTicket({
          ticket_number: ticketNumber,
          status: 'open',
          priority: 'Medium',
          category: 'Technical Issue',
          date_created: new Date().toLocaleDateString(),
          subject: 'Support Request',
          description: 'Your support ticket is being processed by our AI agent. We will respond shortly.',
          agent_response: 'Thank you for contacting us! Our AI agent has analyzed your request and is preparing a detailed response. You will receive an email notification once the ticket is updated.',
          last_updated: new Date().toLocaleString()
        });
        setLoading(false);
      }, 1000);
    } catch (err) {
      setError('Ticket not found. Please check the ticket number and try again.');
      setLoading(false);
    }
  };

  return (
    <>
      <Navigation />
      <main className={styles.container}>
        {/* Background Effects */}
        <div className={styles.background}>
          <div className={styles.gradientOrb1}></div>
          <div className={styles.gradientOrb2}></div>
        </div>

        <div className={styles.content}>
          {/* Page Header */}
          <div className={styles.header}>
            <div className={styles.badge}>
              <span className={styles.badgeDot}>●</span>
              <span>Real-time Tracking</span>
            </div>
            <h1 className={styles.title}>
              Track Your <span className={styles.gradientText}>Ticket</span>
            </h1>
            <p className={styles.description}>
              Enter your ticket number to check the status and view AI agent responses in real-time.
            </p>
          </div>

          {/* Search Box */}
          <div className={styles.searchBox}>
            <form onSubmit={handleSearch} className={styles.searchForm}>
              <div className={styles.searchInputWrapper}>
                <span className={styles.searchIcon}>🔍</span>
                <input
                  type="text"
                  className={styles.searchInput}
                  placeholder="Enter ticket number (e.g., TICKET-0101)"
                  value={ticketNumber}
                  onChange={(e) => setTicketNumber(e.target.value)}
                />
              </div>
              <button type="submit" className={styles.searchButton} disabled={loading}>
                {loading ? (
                  <>
                    <span className={styles.spinner}></span>
                    Searching...
                  </>
                ) : (
                  'Track Ticket'
                )}
              </button>
            </form>
          </div>

          {error && (
            <div className={styles.errorMessage}>
              <span className={styles.errorIcon}>⚠️</span>
              {error}
            </div>
          )}

          {loading && (
            <div className={styles.loadingCard}>
              <div className={styles.loadingSpinner}></div>
              <p>Searching for your ticket...</p>
            </div>
          )}

          {ticket && !loading && (
            <div className={styles.ticketCard}>
              <div className={styles.ticketHeader}>
                <div className={styles.ticketTitle}>
                  <div className={styles.ticketLabel}>Ticket Details</div>
                  <h2>#{ticket.ticket_number}</h2>
                </div>
                <div className={`${styles.statusBadge} ${styles[ticket.status]}`}>
                  <span className={styles.statusDot}></span>
                  {ticket.status.toUpperCase()}
                </div>
              </div>

              <div className={styles.ticketMeta}>
                <div className={styles.metaItem}>
                  <div className={styles.metaIcon}>📋</div>
                  <div className={styles.metaContent}>
                    <div className={styles.metaLabel}>Category</div>
                    <div className={styles.metaValue}>{ticket.category}</div>
                  </div>
                </div>
                <div className={styles.metaItem}>
                  <div className={styles.metaIcon}>⚡</div>
                  <div className={styles.metaContent}>
                    <div className={styles.metaLabel}>Priority</div>
                    <div className={styles.metaValue}>{ticket.priority}</div>
                  </div>
                </div>
                <div className={styles.metaItem}>
                  <div className={styles.metaIcon}>📅</div>
                  <div className={styles.metaContent}>
                    <div className={styles.metaLabel}>Created</div>
                    <div className={styles.metaValue}>{ticket.date_created}</div>
                  </div>
                </div>
                <div className={styles.metaItem}>
                  <div className={styles.metaIcon}>🕐</div>
                  <div className={styles.metaContent}>
                    <div className={styles.metaLabel}>Last Updated</div>
                    <div className={styles.metaValue}>{ticket.last_updated}</div>
                  </div>
                </div>
              </div>

              <div className={styles.ticketSection}>
                <h3 className={styles.sectionTitle}>
                  <span className={styles.sectionIcon}>📝</span>
                  Subject
                </h3>
                <p className={styles.sectionContent}>{ticket.subject}</p>
              </div>

              <div className={styles.ticketSection}>
                <h3 className={styles.sectionTitle}>
                  <span className={styles.sectionIcon}>💬</span>
                  Description
                </h3>
                <p className={styles.sectionContent}>{ticket.description}</p>
              </div>

              {ticket.agent_response && (
                <div className={styles.agentResponse}>
                  <h3 className={styles.agentTitle}>
                    <span className={styles.agentIcon}>🤖</span>
                    AI Agent Response
                  </h3>
                  <div className={styles.agentContent}>
                    {ticket.agent_response}
                  </div>
                </div>
              )}

              <div className={styles.ticketActions}>
                <button
                  className={styles.actionButton}
                  onClick={() => window.location.href = '/support'}
                >
                  Submit New Ticket
                </button>
                <button
                  className={styles.actionButtonSecondary}
                  onClick={() => {
                    setTicket(null);
                    setTicketNumber('');
                  }}
                >
                  Search Another
                </button>
              </div>
            </div>
          )}

          {/* Help Section */}
          {!ticket && !loading && (
            <div className={styles.helpSection}>
              <h3>Need Help?</h3>
              <div className={styles.helpGrid}>
                <div className={styles.helpCard}>
                  <div className={styles.helpIcon}>📧</div>
                  <div className={styles.helpTitle}>Email Confirmation</div>
                  <div className={styles.helpText}>
                    Check your email for the ticket number sent after submission
                  </div>
                </div>
                <div className={styles.helpCard}>
                  <div className={styles.helpIcon}>🔢</div>
                  <div className={styles.helpTitle}>Ticket Format</div>
                  <div className={styles.helpText}>
                    Ticket numbers follow the format: TICKET-XXXX
                  </div>
                </div>
                <div className={styles.helpCard}>
                  <div className={styles.helpIcon}>⏱️</div>
                  <div className={styles.helpTitle}>Response Time</div>
                  <div className={styles.helpText}>
                    AI responses are typically instant, human follow-up within 24h
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>
      </main>
    </>
  );
}
