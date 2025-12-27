import React, { useState } from 'react';
import { useAuth } from '../contexts/AuthContext';
import clsx from 'clsx';
import styles from './AuthComponent.module.css';

function AuthComponent() {
  const { user, signup, signin, signout, isAuthenticated } = useAuth();
  const [isLoginView, setIsLoginView] = useState(true);
  const [formData, setFormData] = useState({
    email: '',
    password: '',
    name: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      let result;
      if (isLoginView) {
        result = await signin(formData.email, formData.password);
      } else {
        result = await signup(formData.email, formData.password, formData.name);
      }

      if (!result.success) {
        setError(result.error || 'An error occurred');
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (isAuthenticated && user) {
    return (
      <div className={styles.authContainer}>
        <div className={styles.userInfo}>
          <h3>Welcome, {user.name || user.email}!</h3>
          <button
            className={clsx('button button--secondary', styles.signOutButton)}
            onClick={signout}
            disabled={loading}
          >
            {loading ? 'Signing out...' : 'Sign Out'}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className={styles.authContainer}>
      <div className={styles.authTabs}>
        <button
          className={clsx(styles.authTab, !isLoginView && styles.activeTab)}
          onClick={() => setIsLoginView(false)}
          disabled={loading}
        >
          Sign Up
        </button>
        <button
          className={clsx(styles.authTab, isLoginView && styles.activeTab)}
          onClick={() => setIsLoginView(true)}
          disabled={loading}
        >
          Sign In
        </button>
      </div>

      {error && <div className={styles.error}>{error}</div>}

      <form onSubmit={handleSubmit} className={styles.authForm}>
        {!isLoginView && (
          <div className={styles.formGroup}>
            <label htmlFor="name">Name</label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required={!isLoginView}
              disabled={loading}
            />
          </div>
        )}

        <div className={styles.formGroup}>
          <label htmlFor="email">Email</label>
          <input
            type="email"
            id="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            required
            disabled={loading}
          />
        </div>

        <div className={styles.formGroup}>
          <label htmlFor="password">Password</label>
          <input
            type="password"
            id="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            required
            disabled={loading}
          />
        </div>

        <button
          type="submit"
          className={clsx('button button--primary', styles.submitButton)}
          disabled={loading}
        >
          {loading ? 'Processing...' : (isLoginView ? 'Sign In' : 'Sign Up')}
        </button>
      </form>
    </div>
  );
}

export default AuthComponent;