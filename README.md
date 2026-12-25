# Transaction review with Azure AI agents

A hands-on workshop for tracing a transaction from customer lookup to a risk assessment and a compliance report. Each exercise adds a piece to the same workflow.

[Architecture](./images/architecture.png) · [Angular client](https://github.com/StavrosKetseas/fraud-alert-management-front) · [Portfolio](https://stavrosketseas.com/#works)

## Start locally · no Azure account needed

Before provisioning anything, check that the workshop files agree with one another. With Python 3.10+ in the repository root:

```sh
python check_samples.py
```

Expected output for the committed sample:

```text
14 customers | 17 transactions | 17 predictions | 13 regulatory sections
```

The check reads [the workshop data](./challenge-0/data/) without importing agents, making network requests or printing customer details. It checks unique customer and transaction IDs, verifies each transaction references a customer, matches prediction keys against transaction IDs and reads the regulatory excerpts one line at a time.

## Follow one transaction

1. Start with a transaction in `transactions.json`. Follow its customer ID into `customers.json`.
2. Use the transaction ID to find the stored score in `ml_predictions.json`. These are sample inputs, not freshly generated predictions.
3. Read the [sequential workflow](./challenge-1/workflow/sequential_workflow.py) alongside the [agents](./challenge-1/agents/). Compare the roles that assemble context, assess the transaction and draft the report.
4. Continue to the [observability exercise](./challenge-3/readme.md) to see where traces and timings are collected.

## Run the cloud workshop

This is a fork of a guided hackathon. Some steps are left to participants. The original course instructions and attribution follow below. Start with [Challenge 0](./challenge-0/readme.md) and work through the challenges in order. Only the sample check above runs independently of Azure.

The full workflow needs access to a provisioned project, model deployments and the configured data services. Provisioning can incur charges. Use a private local `.env` based on [the example](./.env.sample). Use synthetic records throughout. Validate the resource names, Python dependencies and model availability in your environment before deploying.

## Ελληνικά

Το εργαστήριο δείχνει πώς μια συναλλαγή περνά από διαδοχικά στάδια ελέγχου. Για να δείτε αν τα παραδείγματα συνδέονται σωστά, εκτελέστε `python check_samples.py`. Για την πλήρη ροή χρειάζονται πόροι στο Azure.

---

## Original workshop guide

Welcome to the Automated Compliance Agents Hackathon! 🏦 Today, you'll dive into the world of intelligent agent systems powered by Azure AI to revolutionize regulatory compliance in financial services. Get ready for a hands-on, high-impact day of learning and innovation!

## Introduction

Get ready to transform compliance with AI using the revolutionary **Microsoft Agent Framework**! In this hackathon, you'll master the latest enterprise-grade agent technology to build intelligent compliance systems that parse regulations, monitor transactions, and generate transparent audit trails—just like real compliance teams, but faster and more accurate.

Using sequential orchestration, MCP integration, and Agent-to-Agent communication, your specialized agents will collaborate seamlessly to automate complex regulatory workflows in minutes, not months. From data ingestion through risk analysis to compliance reporting and frontend visualization, you'll create a multi-agent system with comprehensive observability and a professional management interface that redefines how financial institutions stay compliant and build trust.

## Learning Objectives 🎯

By participating in this hackathon, you will learn how to:

- **Master Microsoft Agent Framework** using the new enterprise-grade SDK for building, orchestrating, and deploying sophisticated AI agents with sequential workflows and multi-agent systems.
- **Build Specialized Compliance Agents** (Customer Data, Risk Analyzer, Compliance Reporter) with advanced prompt engineering, tool integration, and persistent memory capabilities.
- **Implement MCP Integration** using Model Context Protocol (MCP) servers to connect agents with external compliance systems, alert mechanisms, and enterprise tools seamlessly.
- **Deploy Agent-to-Agent Communication** leveraging A2A protocols for advanced multi-agent interactions and distributed compliance workflows.
- **Apply Enterprise Observability** using OpenTelemetry monitoring, Azure AI Foundry tracking, and comprehensive system observability for production-ready agent systems.
- **Build Production-Ready Frontend** by deploying and integrating an Angular-based fraud alert management interface with real-time dashboards, alert management, and comprehensive analytics visualization.

## Architecture

In this hackathon we will leverage the **Microsoft Agent Framework** to create a sophisticated, enterprise-ready compliance monitoring solution. The architecture evolves from a proven 3-executor sequential pattern to an advanced 4-executor architecture with parallel processing capabilities:

- **Customer Data Agent:** Retrieves and standardizes customer and transaction data from Azure Cosmos DB to enable comprehensive profiling and risk detection.
- **Risk Analyzer Agent:** Assesses fraud risk and compliance by analyzing data against regulatory policies using Azure AI Foundry agents, serving as the decision point for parallel processing.
- **Compliance Report Agent:** Produces formal compliance reports and audit documentation with summaries, findings, and regulatory recommendations using Azure AI Foundry agents, focused purely on audit and compliance analysis.
- **Fraud Alert Agent:** Creates and manages real-time fraud alerts through MCP (Model Context Protocol) integration using Azure AI Foundry agents, handling alert escalation and notification workflows with external systems.

The workflow follows the principle of **"right tool for the right job"** - using Azure AI Foundry agents for conversational AI capabilities and MCP integration where external system connectivity is required. After risk analysis, both compliance reporting and fraud alerting execute in parallel for optimal performance and comprehensive coverage. This orchestration ensures continuous monitoring of flagged events, rapid response to high-risk activities, and robust compliance reporting with full observability.

![Architecture](./images/architecture.png)

## Requirements
To successfully complete this hackathon, you will need the following:

- GitHub account to access the repository and run GitHub Codespaces and Github Copilot.
- Be familiar with Python programming, including handling JSON data and making API calls.​
- Be familiar with Generative AI Solutions and Azure  Services.
- An active Azure subscription, with Owner rights.
- Ability to provision resources in **Sweden Central** or [another supported region](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/models?tabs=global-standard%2Cstandard-chat-completions#global-standard-model-availability).

## Challenges

- **Challenge 00**: **[Setup & Data Ingestion](challenge-0/readme.md)** : Set up your development environment, deploy Azure resources (APIM Basic v2), configure environment variables, and ingest sample data using fraud-api
- **Challenge 01**: **[Microsoft Agent Framework](challenge-1/README.md)**: Learn the Agent Framework, create 2 core agents, build a 3rd auditing agent, implement sequential orchestration, and create sequential workflows
- **Challenge 02**: **[Connect to Alert MCP Server](challenge-2/readme.md)**: Step-by-step connection to your Alert MCP, deploy Container App with OpenAPI, expose as MCP Server, and integrate with orchestration using GitHub Copilot
- **Challenge 03**: **[Making Your AI Agents Less Mysterious (and More Trackable)](challenge-3/readme.md)**: Transform your fraud detection workflow into a fully transparent, enterprise-grade system with comprehensive observability using OpenTelemetry and Azure Application Insights
- **Challenge 04**: **[Fraud Alert Management Frontend](challenge-4/README.md)**: Deploy and integrate a fraud alert management frontend with your agent system, including real-time alert visualization, dashboard analytics, and comprehensive alert management capabilities

## Contributing
We welcome contributions! Please see the [Contributing Guide](CONTRIBUTING.md) for details on coding standards, development environment setup and submission processes.
