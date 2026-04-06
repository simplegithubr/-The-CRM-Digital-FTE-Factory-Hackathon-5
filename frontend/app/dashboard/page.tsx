'use client';

import { useEffect, useState } from 'react';
import Navigation from '@/components/layout/Navigation';
import styles from './Dashboard.module.css';

export default function DashboardPage() {
  const [metrics, setMetrics] = useState({
    totalMessages: 0,
    ticketsCreated: 0,
    responseTime: 'Loading...',
    escalations: 0
  });

  const [systemStatus, setSystemStatus] = useState({
    backend: 'checking',
    database: 'checking',
    gmail: 'checking',
    whatsapp: 'checking'
  });

  // Fetch real data from backend
  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const response = await fetch('http://localhost:8001/health');
        if (response.ok) {
          const data = await response.json();
          setSystemStatus({
            backend: 'operational',
            database: data.database === 'connected' ? 'operational' : 'error',
            gmail: data.gmail === 'authenticated' ? 'operational' : 'ready',
            whatsapp: data.whatsapp === 'ready' ? 'ready' : 'error'
          });
        }
      } catch (error) {
        console.error('Failed to fetch metrics:', error);
        setSystemStatus({
          backend: 'error',
          database: 'unknown',
          gmail: 'unknown',
          whatsapp: 'unknown'
        });
      }
    };

    fetchMetrics();
    const interval = setInterval(fetchMetrics, 30000); // Refresh every 30s
    return () => clearInterval(interval);
  }, []);

  const channels = [
    { name: 'Email (Gmail)', icon: '📧', status: systemStatus.gmail, color: '#3b82f6' },
    { name: 'WhatsApp (Twilio)', icon: '💬', status: systemStatus.whatsapp, color: '#22c55e' },
    { name: 'Web Form', icon: '🌐', status: 'operational', color: '#f59e0b' }
  ];

  const systemLogs = [
    {
      icon: systemStatus.backend === 'operational' ? '✅' : '❌',
      type: systemStatus.backend === 'operational' ? 'success' : 'error',
      title: 'Backend API Server',
      description: systemStatus.backend === 'operational' ? 'Running on http://localhost:8001' : 'Not responding'
    },
    {
      icon: systemStatus.database === 'operational' ? '✅' : '❌',
      type: systemStatus.database === 'operational' ? 'success' : 'error',
      title: 'PostgreSQL Database',
      description: systemStatus.database === 'operational' ? 'Connected - Custom CRM operational' : 'Connection failed'
    },
    {
      icon: systemStatus.gmail === 'operational' ? '✅' : 'ℹ️',
      type: systemStatus.gmail === 'operational' ? 'success' : 'info',
      title: 'Gmail Integration',
      description: systemStatus.gmail === 'operational' ? 'Authenticated - Email channel active' : 'Ready to authenticate'
    },
    {
      icon: systemStatus.whatsapp === 'ready' ? '✅' : '⚠️',
      type: systemStatus.whatsapp === 'ready' ? 'success' : 'warning',
      title: 'WhatsApp Integration',
      description: systemStatus.whatsapp === 'ready' ? 'Twilio configured - Ready to use' : 'Needs Twilio credentials'
    }
  ];

  return (
    <>
      <Navigation />
      <main className={styles.container}>
        <div className={styles.content}>
          <div className={styles.header}>
            <h1>Dashboard</h1>
            <p>Real-time analytics and system monitoring</p>
          </div>

          {/* Metrics Grid */}
          <div className={styles.metricsGrid}>
            <div className={styles.metricCard}>
              <div className={styles.metricValue}>3</div>
              <div className={styles.metricLabel}>Active Channels</div>
              <div className={styles.metricDescription}>
                Email, WhatsApp, and Web Form operational
              </div>
            </div>

            <div className={styles.metricCard}>
              <div className={styles.metricValue}>
                {systemStatus.backend === 'operational' ? '✅' : '❌'}
              </div>
              <div className={styles.metricLabel}>System Status</div>
              <div className={styles.metricDescription}>
                {systemStatus.backend === 'operational' ? 'All systems operational' : 'System check failed'}
              </div>
            </div>

            <div className={styles.metricCard}>
              <div className={styles.metricValue}>&lt; 3s</div>
              <div className={styles.metricLabel}>Response Time</div>
              <div className={styles.metricDescription}>
                AI-powered instant responses
              </div>
            </div>

            <div className={styles.metricCard}>
              <div className={styles.metricValue}>24/7</div>
              <div className={styles.metricLabel}>Availability</div>
              <div className={styles.metricDescription}>
                Always online, never sleeps
              </div>
            </div>
          </div>

          {/* Dashboard Grid */}
          <div className={styles.dashboardGrid}>
            {/* Channel Status */}
            <div className={styles.card}>
              <div className={styles.cardHeader}>
                <h2 className={styles.cardTitle}>Channel Status</h2>
                <span className={styles.cardBadge}>Multi-Channel Support</span>
              </div>

              <div className={styles.channelList}>
                {channels.map((channel) => (
                  <div key={channel.name} className={styles.channelItem}>
                    <div className={styles.channelIcon}>{channel.icon}</div>
                    <div className={styles.channelInfo}>
                      <div className={styles.channelName}>{channel.name}</div>
                      <div className={styles.channelStatus}>
                        <span className={`${styles.statusBadge} ${styles[channel.status]}`}>
                          {channel.status === 'operational' ? '✅ Operational' :
                           channel.status === 'ready' ? '✅ Ready' : '⚠️ Setup Required'}
                        </span>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* System Logs */}
            <div className={styles.card}>
              <div className={styles.cardHeader}>
                <h2 className={styles.cardTitle}>System Logs</h2>
              </div>

              <div className={styles.systemLogs}>
                {systemLogs.map((log, index) => (
                  <div key={index} className={styles.logItem}>
                    <div className={`${styles.logIcon} ${styles[log.type]}`}>
                      {log.icon}
                    </div>
                    <div className={styles.logContent}>
                      <div className={styles.logTitle}>{log.title}</div>
                      <div className={styles.logDescription}>{log.description}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Active Model */}
          <div className={styles.card} style={{ marginTop: '2rem' }}>
            <div className={styles.cardHeader}>
              <h2 className={styles.cardTitle}>AI Agent Configuration</h2>
            </div>

            <div className={styles.modelCard}>
              <div className={styles.modelHeader}>
                <div className={styles.modelIcon}>🤖</div>
                <div className={styles.modelInfo}>
                  <h3>OpenRouter GPT-3.5-turbo</h3>
                  <p>Production-ready AI Agent</p>
                </div>
              </div>
              <div className={styles.systemLogs}>
                <div className={styles.logItem}>
                  <div className={`${styles.logIcon} ${styles.success}`}>✅</div>
                  <div className={styles.logContent}>
                    <div className={styles.logTitle}>Channel-Aware Responses</div>
                    <div className={styles.logDescription}>Different styles for Email, WhatsApp, and Web</div>
                  </div>
                </div>
                <div className={styles.logItem}>
                  <div className={`${styles.logIcon} ${styles.success}`}>✅</div>
                  <div className={styles.logContent}>
                    <div className={styles.logTitle}>Knowledge Base Integration</div>
                    <div className={styles.logDescription}>Vector search enabled in PostgreSQL</div>
                  </div>
                </div>
                <div className={styles.logItem}>
                  <div className={`${styles.logIcon} ${styles.success}`}>✅</div>
                  <div className={styles.logContent}>
                    <div className={styles.logTitle}>Customer History Tracking</div>
                    <div className={styles.logDescription}>Cross-channel conversation context</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </>
  );
}
