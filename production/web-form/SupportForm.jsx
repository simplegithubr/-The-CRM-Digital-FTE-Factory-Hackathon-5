/**
 * Customer Success FTE - Support Form Component
 * React/Next.js component for web support form
 */

import React, { useState } from 'react';
import styles from './SupportForm.module.css';

const SupportForm = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    category: 'general',
    priority: 'medium',
    message: ''
  });

  const [status, setStatus] = useState({
    submitting: false,
    submitted: false,
    error: null,
    ticketNumber: null
  });

  const categories = [
    { value: 'general', label: 'General Inquiry' },
    { value: 'technical', label: 'Technical Issue' },
    { value: 'billing', label: 'Billing Question' },
    { value: 'feature', label: 'Feature Request' },
    { value: 'bug', label: 'Bug Report' },
    { value: 'account', label: 'Account Help' }
  ];

  const priorities = [
    { value: 'low', label: 'Low - General question' },
    { value: 'medium', label: 'Medium - Need help soon' },
    { value: 'high', label: 'High - Blocking my work' },
    { value: 'critical', label: 'Critical - System down' }
  ];

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const validateForm = () => {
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

  const handleSubmit = async (e) => {
    e.preventDefault();

    // Validate
    const validationError = validateForm();
    if (validationError) {
      setStatus({
        submitting: false,
        submitted: false,
        error: validationError,
        ticketNumber: null
      });
      return;
    }

    // Submit
    setStatus({
      submitting: true,
      submitted: false,
      error: null,
      ticketNumber: null
    });

    try {
      const response = await fetch('/api/support/submit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
      });

      const data = await response.json();

      if (response.ok) {
        setStatus({
          submitting: false,
          submitted: true,
          error: null,
          ticketNumber: data.ticket_number
        });

        // Reset form
        setFormData({
          name: '',
          email: '',
          subject: '',
          category: 'general',
          priority: 'medium',
          message: ''
        });
      } else {
        throw new Error(data.error || 'Failed to submit form');
      }
    } catch (error) {
      setStatus({
        submitting: false,
        submitted: false,
        error: error.message || 'An error occurred. Please try again.',
        ticketNumber: null
      });
    }
  };

  if (status.submitted) {
    return (
      <div className={styles.successContainer}>
        <div className={styles.successIcon}>✓</div>
        <h2>Thank You!</h2>
        <p>Your support request has been received.</p>
        <div className={styles.ticketNumber}>
          <strong>Ticket Number:</strong> {status.ticketNumber}
        </div>
        <p className={styles.successMessage}>
          We'll review your inquiry and respond within 24 hours.
          You can check the status of your ticket using the number above.
        </p>
        <button
          className={styles.newRequestButton}
          onClick={() => setStatus({
            submitting: false,
            submitted: false,
            error: null,
            ticketNumber: null
          })}
        >
          Submit Another Request
        </button>
      </div>
    );
  }

  return (
    <div className={styles.formContainer}>
      <div className={styles.formHeader}>
        <h2>Contact Support</h2>
        <p>Need help? Fill out the form below and we'll get back to you soon.</p>
      </div>

      <form onSubmit={handleSubmit} className={styles.form}>
        {status.error && (
          <div className={styles.errorAlert}>
            {status.error}
          </div>
        )}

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
              {categories.map(cat => (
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
              {priorities.map(pri => (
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
          <div className={styles.charCount}>
            {formData.message.length} / 5000 characters
          </div>
        </div>

        <button
          type="submit"
          className={styles.submitButton}
          disabled={status.submitting}
        >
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
          <strong>Response Time:</strong> We typically respond within 24 hours.
          For urgent issues, please mark priority as "High" or "Critical".
        </p>
      </div>
    </div>
  );
};

export default SupportForm;
