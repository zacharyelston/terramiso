# Terramiso v3: Product Requirements Document

> **Document Status**: [Draft]
> **Version**: 0.1
> **Last Updated**: 2025-10-24
> **Author**: Zac Elston
> **Stakeholders**: [Product, Engineering]

---

## 1. Overview & Vision

*A high-level summary of the project. What is Terramiso v3? What is its core purpose and vision?*

Terramiso v3 is a declarative, ephemeral AI infrastructure framework designed for systematic experimentation and evaluation of AI-powered workflows. It extends the principles of Infrastructure as Code (IaC) to the domain of AI, treating prompts, models, evaluation criteria, and even entire RAG knowledge bases as code. Its vision is to provide a reproducible, auditable, and extensible platform where not only the AI contestants are iterable, but so is their knowledge.

## 2. The Problem: Why Now?

*What specific problems are we trying to solve? Why is it important to solve them now? What is the user pain point?*

Building and managing AI systems today is often an ad-hoc, manual process. Engineers and researchers lack the tools to:

*   **Systematically Experiment**: Running and comparing hundreds of variations of prompts, models, and parameters is difficult and error-prone.
*   **Ensure Reproducibility**: Recreating the exact conditions of a previous AI-generated result is nearly impossible.
*   **Manage State**: There is no "state file" for AI experiments, making it hard to track what was run, what the results were, and how they were evaluated.
*   **Evaluate Consistently**: Lacking a standardized way to grade and compare AI outputs.
*   **Control Costs**: Poor visibility into the cost of experiments and operations.

## 3. Goals & Objectives

*What are the primary goals of this project? What are the measurable objectives?*

*   **Goal 1: Enable Systematic Experimentation**: Provide a framework for defining and running large-scale AI experiments declaratively.
    *   **Objective**: Support running at least 100 variations of a workflow in a single `terramiso apply`.
*   **Goal 2: Ensure Full Reproducibility**: Every part of an AI workflow, from prompt to evaluation, should be version-controlled and reproducible.
    *   **Objective**: A user can check out a previous commit and perfectly replay an experiment to get the same results.
*   **Goal 3: Introduce AI State Management**: Create a robust state management system for tracking experiments.
    *   **Objective**: The state file should capture all inputs, outputs, streaming chunks, costs, and evaluation scores for every operation.
*   **Goal 4: Standardize Evaluation**: Provide a declarative way to define and run evaluations against AI outputs.
    *   **Objective**: Support multiple evaluation methods, including human-in-the-loop, programmatic checks, and model-based grading.

*   **Goal 5: Enable RAG-as-Code**: Allow users to declaratively define and provision ephemeral, bespoke RAG knowledge bases as part of an experiment.
    *   **Objective**: A user can define a RAG source in AICL, and Terramiso will automatically create, populate, and tear down the RAG for the duration of the experiment.

## 4. User Personas

*Who are the target users for this product?*

1.  **The AI Engineer / Researcher**: Needs to run and evaluate hundreds of prompt and model variations to find the optimal combination. Cares deeply about reproducibility and systematic testing.
2.  **The DevOps / MLOps Engineer**: Responsible for deploying and managing AI systems in production. Cares about reliability, observability, and cost control.
3.  **The Product Manager**: Needs to understand the performance and quality of different AI features. Cares about consistent evaluation and tracking improvements over time.

## 5. Scope

*What is in scope and what is out of scope for v3?*

### In Scope:

*   **Declarative AICL**: A HCL-based language for defining AI workflows.
*   **State Management**: A robust state backend (e.g., MongoDB) for tracking experiments.
*   **Provider Model**: An extensible provider system for integrating with different AI services (OpenAI, Anthropic, etc.).
*   **Evaluation Framework**: Declarative definition of evaluation criteria and methods.
*   **Streaming Support**: First-class support for capturing and replaying streaming outputs.
*   **CLI Interface**: A powerful CLI for running experiments (`apply`, `plan`, `state query`).
*   **Ephemeral RAG Management**: The ability to create, populate, and destroy on-demand RAG knowledge bases.

### Out of Scope:

*   **UI / Dashboard**: All interactions will be through the CLI and AICL files.
*   **Hosted Service**: Terramiso v3 is a self-hosted framework, not a SaaS platform.
*   **Real-time Model Fine-tuning**: The focus is on inference and evaluation, not training.
*   **Automated Prompt Optimization**: The framework enables experimentation but does not automatically find the best prompt.

## 6. Core Features & Requirements

*A detailed breakdown of the features and their requirements.*

| Feature ID | Feature Name | Description | Priority |
| :--- | :--- | :--- | :--- |
| F-01 | **Declarative AICL Engine** | An engine that can parse and execute AICL files, managing the lifecycle of AI operations. | Must-Have |
| F-02 | **Experiment State Backend** | A state management system that logs all aspects of an experiment to a document database. | Must-Have |
| F-03 | **OpenAI Provider** | A provider to integrate with the OpenAI API, supporting completions, streaming, and cost tracking. | Must-Have |
| F-04 | **Declarative Evaluation** | A system for defining evaluation criteria in AICL and running them against operation outputs. | Must-Have |
| F-05 | **CLI Interface** | A CLI with `plan`, `apply`, and `state` commands for managing experiments. | Must-Have |
| F-06 | **Anthropic Provider** | A provider for the Anthropic API. | Should-Have |
| F-07 | **Human-in-the-Loop Evaluation** | A mechanism to pause execution and prompt for human feedback as part of an evaluation. | Should-Have |
| F-08 | **Ephemeral RAG Provider** | A provider for an on-demand RAG service (e.g., Ragie), allowing for the programmatic creation of knowledge bases. | Should-Have |
| F-09 | **Data Source Resource** | An AICL resource (`data "ragie_document"`) for defining and loading local files or URLs into a RAG. | Should-Have |
| F-10 | **State Query Language** | A rich query language for inspecting and comparing results in the state backend. | Could-Have |

## 7. Technical Requirements

*Non-functional requirements such as performance, security, and extensibility.*

*   **Extensibility**: The provider model must be well-documented and allow third parties to easily add new AI services.
*   **Performance**: A `terramiso plan` for a 100-variation experiment should complete in under 5 seconds.
*   **Security**: All secrets (API keys) must be managed securely and never stored in the state file.
*   **Portability**: The framework should run on macOS, Linux, and Windows (via WSL2).

## 8. Success Metrics

*How will we measure the success of this project?*

*   **Adoption**: Number of internal projects using Terramiso v3 for their AI workflows.
*   **Experimentation Velocity**: The average number of experiments an engineer can run per day increases by 5x.
*   **Time to Reproducibility**: The time it takes to reproduce a specific AI result is reduced from hours/days to under 5 minutes.
*   **Community Contributions**: Number of third-party providers or evaluation methods contributed.

## 9. Open Questions

*A list of questions that need to be answered before or during development.*

1.  What is the optimal database schema for the state backend to balance flexibility and query performance?
2.  How should the CLI handle interactive prompts for human-in-the-loop evaluation without breaking non-interactive CI/CD workflows?
3.  What is the best way to design the provider protocol to support both unary and streaming AI models effectively?
