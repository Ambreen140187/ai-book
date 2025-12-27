import React from 'react';
import clsx from 'clsx';
import styles from './AgentCard.module.css';

function AgentCard({ icon, title, role, description, onClick }) {
  return (
    <div
      className={clsx('agent-card', styles.agentCard)}
      role="region"
      aria-label={`${title} agent card`}
      tabIndex={0}
      onClick={onClick}
      onKeyDown={(e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          onClick && onClick();
        }
      }}
    >
      <div className={clsx('agent-icon', styles.agentIcon)}>
        {icon}
      </div>
      <h3 className={styles.agentTitle}>{title}</h3>
      <p className={styles.agentRole}><strong>Role:</strong> {role}</p>
      <p className={styles.agentDescription}>{description}</p>
    </div>
  );
}

export default AgentCard;