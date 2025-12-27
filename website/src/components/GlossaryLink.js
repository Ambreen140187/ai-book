import React from 'react';
import { useGlossary } from './GlossaryContext';

const GlossaryLink = ({ children, term }) => {
  const { terms } = useGlossary();
  const glossaryTerm = terms[term] || terms[term.toLowerCase()] || terms[term.toUpperCase()];

  if (!glossaryTerm) {
    return <>{children || term}</>;
  }

  return (
    <a
      href="/docs/glossary"
      className="glossary-term-link"
      title={glossaryTerm.definition}
      style={{
        textDecoration: 'underline',
        textDecorationStyle: 'dotted',
        textDecorationColor: '#667eea',
        cursor: 'help',
        color: '#667eea',
        borderBottom: '1px dotted #667eea'
      }}
    >
      {children || term}
    </a>
  );
};

export default GlossaryLink;