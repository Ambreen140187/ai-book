import React, { createContext, useContext, useState, useEffect } from 'react';

const GlossaryContext = createContext();

// Glossary terms and definitions
const glossaryTerms = {
  "AI-Native": {
    term: "AI-Native",
    definition: "Applications that are fundamentally designed around artificial intelligence capabilities from the ground up, rather than simply adding AI as an afterthought to traditional applications."
  },
  "Agent": {
    term: "Agent",
    definition: "An autonomous entity that perceives its environment and takes actions to achieve specific goals. In AI systems, agents often incorporate reasoning, planning, and decision-making capabilities."
  },
  "Authentication": {
    term: "Authentication",
    definition: "The process of verifying the identity of a user, device, or system. In AI applications, this often involves validating access to models and data."
  },
  "Chatbot": {
    term: "Chatbot",
    definition: "An AI system designed to conduct conversations with humans using natural language processing."
  },
  "Claude": {
    term: "Claude",
    definition: "An AI assistant developed by Anthropic, designed to be helpful, harmless, and honest."
  },
  "Data Drift": {
    term: "Data Drift",
    definition: "A phenomenon where the statistical properties of the target variable change over time in unforeseen ways, potentially degrading model performance."
  },
  "Embedding": {
    term: "Embedding",
    definition: "A numerical representation of text, images, or other data in a high-dimensional vector space that captures semantic meaning."
  },
  "Generative AI": {
    term: "Generative AI",
    definition: "AI systems that can create new content, such as text, images, or music, based on patterns learned from training data."
  },
  "Inference": {
    term: "Inference",
    definition: "The process of using a trained machine learning model to make predictions or generate outputs based on new input data."
  },
  "Large Language Model": {
    term: "Large Language Model",
    definition: "A type of artificial intelligence model that processes and generates human-like text based on patterns learned from large amounts of text data."
  },
  "Machine Learning": {
    term: "Machine Learning",
    definition: "A subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed."
  },
  "MLOps": {
    term: "MLOps",
    definition: "The practice of applying DevOps principles to machine learning workflows, including model development, deployment, and monitoring."
  },
  "Prompt Engineering": {
    term: "Prompt Engineering",
    definition: "The practice of designing and refining input prompts to achieve desired outputs from language models."
  },
  "RAG": {
    term: "RAG",
    definition: "Retrieval-Augmented Generation - an approach that combines the generative capabilities of large language models with the precision of information retrieval systems to provide accurate, contextually relevant responses."
  },
  "Reinforcement Learning": {
    term: "Reinforcement Learning",
    definition: "A type of machine learning where an agent learns to make decisions by taking actions in an environment to maximize cumulative reward."
  },
  "Transformer": {
    term: "Transformer",
    definition: "A deep learning architecture that uses self-attention mechanisms to process sequential data, foundational to many modern language models."
  },
  "Vector Database": {
    term: "Vector Database",
    definition: "A specialized database designed to store and efficiently search high-dimensional vector embeddings."
  },
  "Vector Similarity": {
    term: "Vector Similarity",
    definition: "A measure of how similar two vector embeddings are, often used in retrieval systems to find relevant content."
  },
  "Zero-Shot Learning": {
    term: "Zero-Shot Learning",
    definition: "The ability of a model to perform a task without having been explicitly trained on examples of that task."
  }
};

export const GlossaryProvider = ({ children }) => {
  const [terms, setTerms] = useState(glossaryTerms);

  return (
    <GlossaryContext.Provider value={{ terms, setTerms }}>
      {children}
    </GlossaryContext.Provider>
  );
};

export const useGlossary = () => {
  const context = useContext(GlossaryContext);
  if (!context) {
    throw new Error('useGlossary must be used within a GlossaryProvider');
  }
  return context;
};