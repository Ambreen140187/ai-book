import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import clsx from 'clsx';
import styles from './AuthGatedContent.module.css';

function AuthGatedContent({
  children,
  fallback = <p>Please sign in to access this content.</p>,
  showForAuthenticated = true,
  showForAnonymous = true,
  className
}) {
  const { isAuthenticated, user, loading } = useAuth();

  // Show loading state while checking auth status
  if (loading) {
    return (
      <div className={clsx(styles.authGatedContent, className)}>
        <div className={styles.loading}>
          <p>Loading content...</p>
        </div>
      </div>
    );
  }

  // Determine if content should be shown based on authentication status and props
  const shouldShowContent =
    (showForAuthenticated && isAuthenticated) ||
    (showForAnonymous && !isAuthenticated);

  if (!shouldShowContent) {
    return (
      <div className={clsx(styles.authGatedContent, className)}>
        {fallback}
      </div>
    );
  }

  // If authenticated and we have personalized data, we could pass it to children
  const personalizedProps = isAuthenticated && user ? { user } : {};

  return (
    <div className={clsx(styles.authGatedContent, className)}>
      {React.cloneElement(children, { ...children.props, ...personalizedProps })}
    </div>
  );
}

export default AuthGatedContent;