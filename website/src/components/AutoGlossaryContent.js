import React from 'react';
import { useGlossary } from './GlossaryContext';

// Helper function to recursively process child nodes and wrap glossary terms
const processNode = (node, terms) => {
  if (typeof node === 'string') {
    // Sort terms by length (descending) to match longer terms first
    const sortedTerms = Object.keys(terms).sort((a, b) => b.length - a.length);

    let processedText = node;

    // Process each term in the text
    for (const term of sortedTerms) {
      // Create a case-insensitive regex with word boundaries to match the term
      const regex = new RegExp(`\\b${term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'gi');

      processedText = processedText.replace(regex, (match) => {
        // Create a unique marker for this replacement
        return `{{GLOSSARY|${match}|${terms[term].definition}}}`;
      });
    }

    // Split the processed text by our markers and create React elements
    const parts = processedText.split(/(\{\{GLOSSARY\|[^|]+\|[^}]+\}\})/);

    return parts.map((part, index) => {
      if (part.startsWith('{{GLOSSARY|')) {
        const match = part.match(/\{\{GLOSSARY\|([^|]+)\|([^}]+)\}\}/);
        if (match) {
          const term = match[1];
          const definition = match[2];
          return (
            <a
              key={index}
              href="/docs/glossary"
              className="glossary-term-link"
              title={definition}
              style={{
                textDecoration: 'underline',
                textDecorationStyle: 'dotted',
                textDecorationColor: '#667eea',
                cursor: 'help',
                color: '#667eea',
              }}
            >
              {term}
            </a>
          );
        }
      }
      return part;
    });
  } else if (React.isValidElement(node)) {
    // Recursively process React element children
    return React.cloneElement(node, {
      children: React.Children.map(node.props.children, child => processNode(child, terms))
    });
  }
  return node;
};

const AutoGlossaryContent = ({ children }) => {
  const { terms } = useGlossary();

  // Process all children to add glossary links
  const processedChildren = React.Children.map(children, child =>
    processNode(child, terms)
  );

  return <>{processedChildren}</>;
};

export default AutoGlossaryContent;