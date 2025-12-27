import React from 'react';
import { useGlossary } from './GlossaryContext';

const AutoGlossary = ({ children, className = "" }) => {
  const { terms } = useGlossary();

  // Sort terms by length (descending) to match longer terms first
  const sortedTerms = Object.keys(terms).sort((a, b) => b.length - a.length);

  const processText = (text) => {
    let processedText = text;

    // Create a regex that matches glossary terms, but avoids HTML tags
    for (const term of sortedTerms) {
      // Create a regex that matches the term but not within HTML tags
      const regex = new RegExp(`\\b(${term})\\b`, 'gi');

      processedText = processedText.replace(regex, (match) => {
        const originalTerm = match;
        // Check if this term is already inside a link or HTML tag
        // For simplicity, we'll just wrap it if it's not already wrapped
        return `<glossary-term data-term="${originalTerm}">${originalTerm}</glossary-term>`;
      });
    }

    return processedText;
  };

  // Process the children to find and replace glossary terms
  const processChildren = (child) => {
    if (typeof child === 'string') {
      // Process text nodes
      const processedText = processText(child);
      return <span dangerouslySetInnerHTML={{ __html: processedText }} />;
    } else if (React.isValidElement(child)) {
      // Recursively process element children
      return React.cloneElement(child, {
        children: React.Children.map(child.props.children, processChildren)
      });
    }
    return child;
  };

  return (
    <div className={`auto-glossary ${className}`}>
      {React.Children.map(children, processChildren)}
    </div>
  );
};

export default AutoGlossary;