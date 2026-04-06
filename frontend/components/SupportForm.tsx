'use client';

import { useState, useEffect } from 'react';
import { api, SupportFormData, FormConfig } from '@/lib/api';
import styles from './SupportForm.module.css';

export default function SupportForm() {
  const [formData, setFormData] = useState<SupportFormData>({
    name: '',
    email: '',
    subject: '',
    category: 'general',
    priority: 'medium',
    message: '',
  });

  const [formConfig, setFormConfig] = useState<FormConfig | null>(null);
  const [status, setStatus] = useState({
    submitting: false,
    submitted: false,
    error: null as string | null,
    ticketNumber: null as string | null,
    agentResponse: null as string | null,
  });

  // Load form configuration from backend
  useEffect(() => {
    const loadConfig = async () => {
      try {
        const config = await api.getFormConfig();
        setFormConfig(config);
      } catch (error) {
        console.error('Failed to load form config:', error);
        // Use default config if backend fails
        setFormConfig({
          categories: [
            { value: 'general', label: 'General Inquiry' },
            { value: 'technical', label: 'Technical Issue' },
            { value: 'billing', label: 'Billing Question' },
            { value: 'feature', label: 'Feature Request' },
            { value: 'bug', label: 'Bug Report' },
            { value: 'account', label: 'Account Help' },
          ],
          priorities: [
            { value: 'low', label: 'Low - General question' },
            { value: 'medium', label: 'Medium - Need help soon' },
            { value: 'high', label: 'High - Blocking my work' },
            { value: 'critical', label: 'Critical - System down' },
          ],
        });
      }
    };

    loadConfig();
  }, []);

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const validateForm = (): string | null => {
    if (!formData.name.trim()) {
      return 'Please enter your name';
    }
    if (!formData.email.trim()) {
      return 'Please enter your email';
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
      return 'Please enter a valid email address';
    }
    if (!formData.message.trim()) {
      return 'Please enter your message';
    }
    if (formData.message.trim().length < 10) {
      return 'Message must be at least 10 characters';
    }
    return null;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Validate
    const validationError = validateForm();
    if (validationError) {
      setStatus({
        submitting: false,
        submitted: false,
        error: validationError,
        ticketNumber: null,
      });
      return;
    }

    // Submit
    setStatus({
      submitting: true,
      submitted: false,
      error: null,
      ticketNumber: null,
    });

    try {
      const response = await api.submitSupportForm(formData);

      setStatus({
        submitting: false,
        submitted: true,
        error: null,
        ticketNumber: response.ticket_number,
        agentResponse: response.agent_response || null,
      });

      // Reset form
      setFormData({
        name: '',
        email: '',
        subject: '',
        category: 'general',
        priority: 'medium',
        message: '',
      });
    } catch (error: any) {
      setStatus({
        submitting: false,
        submitted: false,
        error: error.response?.data?.detail || error.message || 'An error occurred. Please try again.',
        ticketNumber: null,
      });
    }
  };

  if (status.submitted) {
    return (
      <div className={styles.successContainer}>
        <div className={styles.successIcon}>✓</div>
        <h2>Thank You!</h2>
        <p>Your support request has been received and processed by our AI agent.</p>
        <div className={styles.ticketNumber}>
          <strong>Ticket Number:</strong> {status.ticketNumber}
        </div>

        {status.agentResponse && (
          <div className={styles.agentResponse}>
            <h3>AI Agent Response:</h3>
            <div className={styles.responseContent}>
              {status.agentResponse}
            </div>
          </div>
        )}

        <p className={styles.successMessage}>
          If you need further assistance, feel free to submit another request or contact us directly.
        </p>
        <button
          className={styles.newRequestButton}
          onClick={() =>
            setStatus({
              submitting: false,
              submitted: false,
              error: null,
              ticketNumber: null,
              agentResponse: null,
            })
          }
        >
          Submit Another Request
        </button>
      </div>
    );
  }

  if (!formConfig) {
    return (
      <div className={styles.formContainer}>
        <div className={styles.loading}>Loading form...</div>
      </div>
    );
  }

  return (
    <div className={styles.formContainer}>
      <div className={styles.formHeader}>
        <h2>Contact Support</h2>
        <p>Need help? Fill out the form below and we&apos;ll get back to you soon.</p>
      </div>

      <form onSubmit={handleSubmit} className={styles.form}>
        {status.error && <div className={styles.errorAlert}>{status.error}</div>}

        <div className={styles.formRow}>
          <div className={styles.formGroup}>
            <label htmlFor="name" className={styles.label}>
              Name <span className={styles.required}>*</span>
            </label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              className={styles.input}
              placeholder="Your full name"
              required
            />
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="email" className={styles.label}>
              Email <span className={styles.required}>*</span>
            </label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              className={styles.input}
              placeholder="your.email@example.com"
              required
            />
          </div>
        </div>

        <div className={styles.formGroup}>
          <label htmlFor="subject" className={styles.label}>
            Subject
          </label>
          <input
            type="text"
            id="subject"
            name="subject"
            value={formData.subject}
            onChange={handleChange}
            className={styles.input}
            placeholder="Brief description of your issue"
          />
        </div>

        <div className={styles.formRow}>
          <div className={styles.formGroup}>
            <label htmlFor="category" className={styles.label}>
              Category <span className={styles.required}>*</span>
            </label>
            <select
              id="category"
              name="category"
              value={formData.category}
              onChange={handleChange}
              className={styles.select}
              required
            >
              {formConfig.categories.map((cat) => (
                <option key={cat.value} value={cat.value}>
                  {cat.label}
                </option>
              ))}
            </select>
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="priority" className={styles.label}>
              Priority <span className={styles.required}>*</span>
            </label>
            <select
              id="priority"
              name="priority"
              value={formData.priority}
              onChange={handleChange}
              className={styles.select}
              required
            >
              {formConfig.priorities.map((pri) => (
                <option key={pri.value} value={pri.value}>
                  {pri.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className={styles.formGroup}>
          <label htmlFor="message" className={styles.label}>
            Message <span className={styles.required}>*</span>
          </label>
          <textarea
            id="message"
            name="message"
            value={formData.message}
            onChange={handleChange}
            className={styles.textarea}
            placeholder="Please describe your issue in detail..."
            rows={6}
            required
          />
          <div className={styles.charCount}>{formData.message.length} / 5000 characters</div>
        </div>

        <button type="submit" className={styles.submitButton} disabled={status.submitting}>
          {status.submitting ? (
            <>
              <span className={styles.spinner}></span>
              Submitting...
            </>
          ) : (
            'Submit Request'
          )}
        </button>
      </form>

      <div className={styles.formFooter}>
        <p>
          <strong>Response Time:</strong> We typically respond within 24 hours. For urgent issues,
          please mark priority as &quot;High&quot; or &quot;Critical&quot;.
        </p>
      </div>
    </div>
  );
}
