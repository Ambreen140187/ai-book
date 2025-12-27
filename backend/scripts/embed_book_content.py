import asyncio
import os
import sys
from pathlib import Path

# Add the backend directory to the path so we can import our modules
sys.path.append(str(Path(__file__).parent.parent))

from api.rag.qdrant_client import QdrantClient
from api.rag.rag_service import Document
from dotenv import load_dotenv

load_dotenv()

async def load_book_content():
    """
    Load book content from the Docusaurus docs directory
    This is a simplified version - in reality, you'd parse the MD/MDX files properly
    """
    # For now, we'll create mock content based on the book structure we created
    book_content = [
        {
            "id": "intro",
            "content": """
# Introduction to AI-Native Development

Welcome to the comprehensive guide on AI-Native applications. This book explores the principles, patterns, and practices for building applications that are fundamentally designed around artificial intelligence capabilities.

## What You'll Learn

In this book, we'll cover:

- The fundamental principles of AI-Native development
- Retrieval-Augmented Generation (RAG) systems
- Intelligent agent architectures
- Building secure and authenticated AI applications
- Performance optimization for AI systems
- Real-world implementation patterns

## Who Should Read This

This book is designed for:

- Software engineers looking to integrate AI into their applications
- Product managers planning AI features
- Technical leaders architecting AI systems
- Developers interested in cutting-edge AI technologies
""",
            "metadata": {
                "title": "Introduction to AI-Native Development",
                "chapter": "intro",
                "section": "introduction",
                "type": "introduction"
            }
        },
        {
            "id": "ch1_topic1",
            "content": """
# Chapter 1: Foundations of AI-Native Development
## Topic 1.1: Understanding AI-Native vs Traditional Applications

AI-Native applications are fundamentally different from traditional applications that simply incorporate AI as an additional feature. In AI-Native applications, artificial intelligence is not an add-on but rather the core driver of the application's functionality, user experience, and business logic.

Traditional applications typically follow a deterministic approach where the software executes predefined rules and logic based on input. In contrast, AI-Native applications leverage machine learning models, natural language processing, and intelligent algorithms as the primary mechanism for delivering value to users.

### Key Characteristics of AI-Native Applications

- **Adaptive Behavior**: AI-Native applications learn from data and adapt their behavior over time, improving their performance and relevance.
- **Intelligent Decision Making**: These applications make decisions based on complex pattern recognition rather than simple rule-based logic.
- **Data-Driven Architecture**: The architecture is designed to efficiently process and learn from large volumes of data.
- **Uncertainty Management**: AI-Native systems handle uncertainty and probabilistic outcomes as a core part of their operation.
""",
            "metadata": {
                "title": "Understanding AI-Native vs Traditional Applications",
                "chapter": "ch1",
                "section": "topic1",
                "type": "content"
            }
        },
        {
            "id": "ch1_topic2",
            "content": """
# Chapter 1: Foundations of AI-Native Development
## Topic 1.2: Core Principles of AI-Native Architecture

Building effective AI-Native applications requires adherence to several core principles that differ significantly from traditional software architecture.

### Data-Centric Design

The architecture should prioritize data flow, storage, and processing capabilities. Data pipelines must be designed to support continuous learning and model updates.

### Model Lifecycle Management

AI-Native applications must incorporate systems for model training, validation, deployment, monitoring, and updating. This includes A/B testing of models and rollback capabilities.

### Intelligent Caching

Traditional caching strategies may not be sufficient for AI-Native applications. Intelligent caching considers the dynamic nature of AI-generated responses and model outputs.

### Explainability and Transparency

Users need to understand how AI-driven decisions are made. The architecture should support explainable AI patterns and provide transparency into model behavior.

### Ethical AI Considerations

The architecture must incorporate mechanisms to ensure fairness, reduce bias, and maintain ethical standards in AI decision-making.
""",
            "metadata": {
                "title": "Core Principles of AI-Native Architecture",
                "chapter": "ch1",
                "section": "topic2",
                "type": "content"
            }
        },
        {
            "id": "ch2_topic1",
            "content": """
# Chapter 2: AI Infrastructure and Deployment Patterns
## Topic 2.1: Scalable AI Infrastructure Design

Building scalable AI infrastructure requires a fundamentally different approach compared to traditional application infrastructure. AI applications have unique requirements including GPU resources, large-scale data processing, model training workloads, and inference optimization.

### Key Components of AI Infrastructure

**Compute Resources**: AI applications require specialized hardware including GPUs, TPUs, or other AI accelerators. Infrastructure must support both training workloads (which are typically batch-oriented and resource-intensive) and inference workloads (which require low latency and high throughput).

**Data Storage and Processing**: AI systems need robust data pipelines to handle training data, model artifacts, and real-time data streams. This includes both structured and unstructured data storage solutions.

**Model Management**: Systems for versioning, storing, and deploying machine learning models. This includes model registries, A/B testing frameworks, and rollback capabilities.

**Monitoring and Observability**: Specialized monitoring for AI systems that tracks model performance, data drift, concept drift, and prediction accuracy over time.

### Infrastructure Patterns

**MLOps Pipelines**: Automated pipelines for model training, validation, deployment, and monitoring. These pipelines should support continuous integration and deployment for machine learning models.

**Serverless AI Functions**: Using serverless architectures for AI inference to optimize cost and scale automatically with demand.

**Edge AI Deployment**: Strategies for deploying AI models at the edge to reduce latency and improve user experience.
""",
            "metadata": {
                "title": "Scalable AI Infrastructure Design",
                "chapter": "ch2",
                "section": "topic1",
                "type": "content"
            }
        },
        {
            "id": "ch2_topic2",
            "content": """
# Chapter 2: AI Infrastructure and Deployment Patterns
## Topic 2.2: Deployment Strategies for AI Applications

Deploying AI applications presents unique challenges that require specialized strategies and tools.

### Model Deployment Patterns

**Monolithic Deployment**: Deploying the entire application with the model as a single unit. This approach is simple but can be inefficient for model updates.

**Microservice Architecture**: Separating model inference into dedicated microservices that can be scaled and updated independently.

**Model Serving Platforms**: Using specialized platforms for model serving that handle scaling, monitoring, and versioning automatically.

### Continuous Deployment for AI

AI applications require continuous deployment strategies that account for model performance, data drift, and user feedback. This includes:

- Automated model validation before deployment
- Gradual rollout strategies (canary deployments)
- Performance monitoring and rollback triggers
- A/B testing frameworks for comparing model versions

### Performance Optimization

Optimizing AI application performance involves:

- Model quantization and compression
- Inference optimization techniques
- Caching strategies for common predictions
- Load balancing for inference requests.
""",
            "metadata": {
                "title": "Deployment Strategies for AI Applications",
                "chapter": "ch2",
                "section": "topic2",
                "type": "content"
            }
        },
        {
            "id": "ch3_topic1",
            "content": """
# Chapter 3: Retrieval-Augmented Generation (RAG) Systems
## Topic 3.1: Understanding RAG Architecture

Retrieval-Augmented Generation (RAG) is a powerful approach that combines the generative capabilities of large language models with the precision of information retrieval systems. This architecture enables AI applications to provide accurate, contextually relevant responses based on specific knowledge sources.

### Core Components of RAG Systems

**Retriever Component**: The retriever is responsible for searching and finding relevant documents or passages from a knowledge base. It typically uses vector similarity search to find content semantically related to the user's query.

**Generator Component**: The generator is usually a large language model that takes the retrieved documents and the original query to produce a final response. It synthesizes information from the retrieved documents to answer the user's question.

**Knowledge Base**: A structured or unstructured collection of documents that serve as the source of truth for the RAG system. This can include documentation, articles, FAQs, or any other relevant content.

### How RAG Works

1. **Query Processing**: The user's input is processed and potentially transformed into a search query
2. **Document Retrieval**: Relevant documents are retrieved from the knowledge base using similarity search
3. **Context Construction**: The retrieved documents are combined with the original query to create context
4. **Response Generation**: The generator creates a response based on the context and query
5. **Post-Processing**: The response may be refined or validated before being returned to the user

### Benefits of RAG Systems

- **Accuracy**: Responses are grounded in specific, retrieved documents
- **Updatability**: Knowledge base can be updated without retraining the model
- **Transparency**: Users can see which documents informed the response
- **Domain Specificity**: Can be tailored to specific domains or knowledge bases.
""",
            "metadata": {
                "title": "Understanding RAG Architecture",
                "chapter": "ch3",
                "section": "topic1",
                "type": "content"
            }
        },
        {
            "id": "ch3_topic2",
            "content": """
# Chapter 3: Retrieval-Augmented Generation (RAG) Systems
## Topic 3.2: Implementing RAG with Vector Databases

Vector databases are essential for efficient document retrieval in RAG systems. They store document embeddings and enable fast similarity search to find relevant content.

### Vector Embeddings

Vector embeddings convert text into high-dimensional numerical representations that capture semantic meaning. Similar content has similar vector representations, enabling semantic search.

### Popular Vector Database Options

**Qdrant**: A high-performance vector database that supports various distance metrics and provides efficient similarity search.

**Pinecone**: A managed vector database service that handles scaling and optimization automatically.

**Weaviate**: An open-source vector database with GraphQL API and built-in machine learning capabilities.

**Milvus**: A highly scalable vector database designed for similarity search at scale.

### RAG Implementation Patterns

**Indexing Pipeline**: Documents must be processed and converted to embeddings before being stored in the vector database. This typically involves chunking documents into smaller pieces and generating embeddings for each chunk.

**Query Pipeline**: User queries are converted to embeddings and searched against the vector database to find relevant content.

**Re-ranking**: After initial retrieval, results can be re-ranked using additional techniques to improve relevance.

### Challenges and Solutions

**Context Length Limitations**: Large language models have token limits, so retrieved content must be carefully selected and potentially summarized.

**Retrieval Quality**: Ensuring the most relevant documents are retrieved requires careful tuning of embedding models and search parameters.

**Latency**: Balancing retrieval quality with response time requires optimization of both the vector database and the overall pipeline.
""",
            "metadata": {
                "title": "Implementing RAG with Vector Databases",
                "chapter": "ch3",
                "section": "topic2",
                "type": "content"
            }
        },
        {
            "id": "ch4_topic1",
            "content": """
# Chapter 4: Intelligent Agent Systems
## Topic 4.1: Agent Architecture and Design Patterns

Intelligent agents are autonomous entities that perceive their environment and take actions to achieve specific goals. In AI-Native applications, agents serve as specialized components that handle complex tasks requiring reasoning, planning, and decision-making capabilities.

### Agent Components

**Perception Module**: The agent's ability to sense and interpret its environment. This includes processing inputs from various sources such as user queries, system events, or external APIs.

**Reasoning Engine**: The core intelligence of the agent that processes information, makes decisions, and plans actions. This often involves complex algorithms for reasoning under uncertainty.

**Action Execution**: The agent's capability to perform actions in its environment, whether that's calling APIs, updating databases, or generating responses.

**Memory System**: Agents need to maintain state and remember past interactions to provide coherent and contextually relevant responses.

### Agent Types

**Reactive Agents**: Simple agents that respond directly to environmental stimuli without maintaining complex internal states.

**Deliberative Agents**: Agents that use planning and reasoning to determine the best course of action based on their goals and environment.

**Learning Agents**: Agents that improve their performance over time through experience and feedback.

### Agent Communication

Agents often need to communicate with each other and with external systems. This requires:

- Standardized message formats
- Coordination protocols
- Task delegation mechanisms
- State synchronization.
""",
            "metadata": {
                "title": "Agent Architecture and Design Patterns",
                "chapter": "ch4",
                "section": "topic1",
                "type": "content"
            }
        },
        {
            "id": "ch4_topic2",
            "content": """
# Chapter 4: Intelligent Agent Systems
## Topic 4.2: Building Multi-Agent Systems

Complex AI applications often require multiple specialized agents working together to achieve sophisticated goals.

### Coordination Strategies

**Centralized Control**: A central coordinator manages all agents and their interactions. This approach provides clear oversight but can become a bottleneck.

**Decentralized Coordination**: Agents coordinate directly with each other using protocols and negotiation mechanisms. This approach scales better but can be more complex to implement.

**Hierarchical Organization**: Agents are organized in a hierarchy with different levels of authority and responsibility.

### Agent Specialization

Different agents can be specialized for specific tasks:

- **Information Retrieval Agents**: Specialized in finding and retrieving relevant information
- **Planning Agents**: Focused on creating and executing plans to achieve goals
- **Communication Agents**: Handle user interaction and natural language processing
- **Monitoring Agents**: Track system performance and user satisfaction

### Implementation Considerations

Building effective multi-agent systems requires careful attention to:

- **Consistency**: Ensuring agents maintain consistent views of the world
- **Scalability**: Designing systems that can handle increasing numbers of agents
- **Fault Tolerance**: Building resilience against agent failures
- **Security**: Protecting against malicious agents or compromised components.
""",
            "metadata": {
                "title": "Building Multi-Agent Systems",
                "chapter": "ch4",
                "section": "topic2",
                "type": "content"
            }
        },
        {
            "id": "ch5_topic1",
            "content": """
# Chapter 5: Security and Authentication in AI Systems
## Topic 5.1: Security Considerations for AI-Native Applications

AI-Native applications introduce unique security challenges that require specialized approaches. Traditional security measures must be enhanced to address the specific risks associated with AI systems.

### Data Security in AI Systems

**Training Data Protection**: AI models often require large amounts of training data that may contain sensitive information. It's crucial to implement proper data access controls, anonymization techniques, and secure data handling practices.

**Model Security**: AI models themselves can be targets for attacks. Adversarial attacks can manipulate model behavior, while model extraction attacks attempt to steal proprietary model parameters.

**Inference Data Protection**: Data sent to AI models for processing may contain sensitive information. Encryption and secure transmission protocols are essential.

### Threat Modeling for AI Applications

**Adversarial Attacks**: Deliberate inputs designed to fool AI models. These can include adversarial examples that cause incorrect model outputs.

**Prompt Injection**: Malicious inputs designed to manipulate the behavior of language models by injecting instructions or data that override intended behavior.

**Data Poisoning**: Introducing malicious data into training datasets to compromise model behavior.

**Model Inversion**: Attempts to extract sensitive information about training data from the model itself.

### Security Controls

**Input Validation**: Implementing robust input validation to prevent malicious inputs from affecting model behavior.

**Output Filtering**: Ensuring that model outputs don't contain sensitive information or inappropriate content.

**Access Controls**: Implementing proper authentication and authorization mechanisms for AI model access.

**Monitoring and Detection**: Implementing systems to detect unusual patterns in model usage or outputs that might indicate attacks.
""",
            "metadata": {
                "title": "Security Considerations for AI-Native Applications",
                "chapter": "ch5",
                "section": "topic1",
                "type": "content"
            }
        },
        {
            "id": "ch5_topic2",
            "content": """
# Chapter 5: Security and Authentication in AI Systems
## Topic 5.2: Authentication and Authorization for AI Applications

Authentication and authorization in AI applications require special considerations due to the nature of AI interactions and the sensitivity of the data involved.

### Authentication Patterns

**User Authentication**: Traditional user authentication with additional considerations for AI applications, including secure credential handling and multi-factor authentication.

**Service Authentication**: Authentication between AI services and other system components, often using API keys, certificates, or OAuth tokens.

**Model Authentication**: Verifying the identity and integrity of AI models to prevent model substitution attacks.

### Authorization Strategies

**Role-Based Access Control (RBAC)**: Defining roles and permissions for different types of users and their access to AI capabilities.

**Attribute-Based Access Control (ABAC)**: Using attributes such as user roles, data sensitivity, and context to make authorization decisions.

**API Gateway Authorization**: Using API gateways to enforce authorization policies for AI model access.

### Best Practices

**Principle of Least Privilege**: Ensuring that users and services have only the minimum permissions necessary to perform their functions.

**Regular Access Reviews**: Periodically reviewing and updating access permissions to ensure they remain appropriate.

**Secure Configuration Management**: Properly securing configuration files and environment variables that contain sensitive information.

**Comprehensive Logging**: Maintaining detailed logs of AI system access and usage for security monitoring and incident response.

### Privacy Considerations

AI systems must be designed with privacy in mind:

- Data minimization principles
- Right to be forgotten implementations
- Consent management for data usage
- Transparency in data handling practices.
""",
            "metadata": {
                "title": "Authentication and Authorization for AI Applications",
                "chapter": "ch5",
                "section": "topic2",
                "type": "content"
            }
        },
        {
            "id": "glossary",
            "content": """
# Glossary

This glossary provides definitions for key terms used throughout the AI-Native Book, particularly those related to AI, RAG (Retrieval-Augmented Generation), and Agent systems.

## A

**AI-Native**: Applications that are fundamentally designed around artificial intelligence capabilities from the ground up, rather than simply adding AI as an afterthought to traditional applications.

**Agent**: An autonomous entity that perceives its environment and takes actions to achieve specific goals. In AI systems, agents often incorporate reasoning, planning, and decision-making capabilities.

**Authentication**: The process of verifying the identity of a user, device, or system. In AI applications, this often involves validating access to models and data.

## C

**Chatbot**: An AI system designed to conduct conversations with humans using natural language processing.

**Claude**: An AI assistant developed by Anthropic, designed to be helpful, harmless, and honest.

## D

**Data Drift**: A phenomenon where the statistical properties of the target variable change over time in unforeseen ways, potentially degrading model performance.

## E

**Embedding**: A numerical representation of text, images, or other data in a high-dimensional vector space that captures semantic meaning.

## G

**Generative AI**: AI systems that can create new content, such as text, images, or music, based on patterns learned from training data.

## I

**Inference**: The process of using a trained machine learning model to make predictions or generate outputs based on new input data.

## L

**Large Language Model (LLM)**: A type of artificial intelligence model that processes and generates human-like text based on patterns learned from large amounts of text data.

## M

**Machine Learning**: A subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.

**MLOps**: The practice of applying DevOps principles to machine learning workflows, including model development, deployment, and monitoring.

## P

**Prompt Engineering**: The practice of designing and refining input prompts to achieve desired outputs from language models.

## R

**RAG (Retrieval-Augmented Generation)**: An approach that combines the generative capabilities of large language models with the precision of information retrieval systems to provide accurate, contextually relevant responses.

**Reinforcement Learning**: A type of machine learning where an agent learns to make decisions by taking actions in an environment to maximize cumulative reward.

## T

**Transformer**: A deep learning architecture that uses self-attention mechanisms to process sequential data, foundational to many modern language models.

## V

**Vector Database**: A specialized database designed to store and efficiently search high-dimensional vector embeddings.

**Vector Similarity**: A measure of how similar two vector embeddings are, often used in retrieval systems to find relevant content.

## Z

**Zero-Shot Learning**: The ability of a model to perform a task without having been explicitly trained on examples of that task.
""",
            "metadata": {
                "title": "Glossary",
                "chapter": "glossary",
                "section": "glossary",
                "type": "glossary"
            }
        }
    ]

    return book_content

async def embed_book_content():
    """
    Embed the book content into Qdrant
    """
    print("Initializing Qdrant client...")
    qdrant_client = QdrantClient()

    print("Loading book content...")
    book_content = await load_book_content()

    print(f"Found {len(book_content)} documents to embed...")

    # Convert to Document objects
    documents = []
    for item in book_content:
        doc = Document(
            id=item["id"],
            content=item["content"],
            metadata=item["metadata"]
        )
        documents.append(doc)

    print("Embedding documents into Qdrant...")
    rag_service = __import__('api.rag.rag_service', fromlist=['RAGService']).RAGService(qdrant_client)
    inserted_ids = await rag_service.embed_documents(documents)

    print(f"Successfully embedded {len(inserted_ids)} documents into Qdrant!")
    print("Document IDs:", inserted_ids)

    return inserted_ids

if __name__ == "__main__":
    asyncio.run(embed_book_content())