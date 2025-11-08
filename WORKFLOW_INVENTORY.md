# n8n Workflow Inventory

*Last Updated: `date +%Y-%m-%d`*

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Statistics Overview](#statistics-overview)
3. [Quick Reference](#quick-reference)
   - [AI Services Used](#ai-services-used)
   - [Database Integrations](#database-integrations)
   - [Platform Integrations](#platform-integrations)
4. [Workflows by Category](#workflows-by-category)
   - [AI Research RAG and Data Analysis](#ai-research-rag-and-data-analysis) (37)
   - [Airtable](#airtable) (5)
   - [Database and Storage](#database-and-storage) (5)
   - [Discord](#discord) (3)
   - [Forms and Surveys](#forms-and-surveys) (3)
   - [Gmail and Email Automation](#gmail-and-email-automation) (20)
   - [Google Drive and Google Sheets](#google-drive-and-google-sheets) (17)
   - [HR and Recruitment](#hr-and-recruitment) (4)
   - [Instagram Twitter Social Media](#instagram-twitter-social-media) (10)
   - [Notion](#notion) (9)
   - [OpenAI and LLMs](#openai-and-llms) (79)
   - [Other Integrations and Use Cases](#other-integrations-and-use-cases) (29)
   - [PDF and Document Processing](#pdf-and-document-processing) (16)
   - [Root](#root) (1)
   - [Slack](#slack) (9)
   - [Telegram](#telegram) (21)
   - [WhatsApp](#whatsapp) (4)
   - [WordPress](#wordpress) (6)
   - [devops](#devops) (2)
5. [Search Tags](#search-tags)

---

## Executive Summary

This inventory catalogs **280 n8n workflow templates** organized across **19 categories**. 
These workflows demonstrate automation capabilities spanning AI/ML integrations, document processing, 
communication platforms, data management, and business operations.

### Key Highlights

- **280** production-ready workflow templates
- **8** AI service integrations (OpenAI, Gemini, Claude, Mistral, and more)
- **10** database systems supported
- **14** platform integrations
- **19** functional categories

### Primary Use Cases

1. **AI & LLM Operations** - Advanced AI agents, RAG systems, and chatbots
2. **Document Processing** - PDF extraction, OCR, and document automation
3. **Communication Automation** - Email, Telegram, WhatsApp, and Slack integrations
4. **Data Management** - Database operations, ETL pipelines, and data analysis
5. **Business Workflows** - HR, recruitment, customer service, and operations

---

## Statistics Overview

### Workflows by Category

| Category | Workflow Count | Percentage |
|----------|---------------|------------|
| OpenAI and LLMs | 79 | 28.2% |
| AI Research RAG and Data Analysis | 37 | 13.2% |
| Other Integrations and Use Cases | 29 | 10.4% |
| Telegram | 21 | 7.5% |
| Gmail and Email Automation | 20 | 7.1% |
| Google Drive and Google Sheets | 17 | 6.1% |
| PDF and Document Processing | 16 | 5.7% |
| Instagram Twitter Social Media | 10 | 3.6% |
| Notion | 9 | 3.2% |
| Slack | 9 | 3.2% |
| WordPress | 6 | 2.1% |
| Database and Storage | 5 | 1.8% |
| Airtable | 5 | 1.8% |
| HR and Recruitment | 4 | 1.4% |
| WhatsApp | 4 | 1.4% |
| Forms and Surveys | 3 | 1.1% |
| Discord | 3 | 1.1% |
| devops | 2 | 0.7% |
| Root | 1 | 0.4% |

---

## Quick Reference

### AI Services Used

The workflows utilize the following AI/LLM services:

- **Claude**
- **Gemini**
- **Groq**
- **Hugging Face**
- **Llama**
- **Mistral**
- **Ollama**
- **OpenAI**

### Database Integrations

Supported database systems:

- **Airtable**
- **Google Sheets**
- **MongoDB**
- **MySQL**
- **Notion**
- **Pinecone**
- **PostgreSQL**
- **Qdrant**
- **Redis**
- **Supabase**

### Platform Integrations

Major platform integrations include:

- **Discord**
- **Dropbox**
- **Email**
- **Facebook**
- **GitHub**
- **Gmail**
- **Google Drive**
- **Jira**
- **LinkedIn**
- **Slack**
- **Telegram**
- **Twitter**
- **WhatsApp**
- **WordPress**

---

## Workflows by Category

### AI Research RAG and Data Analysis

**Total Workflows:** 37

#### Open Deep Research - AI-Powered Autonomous Research Workflow

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Open Deep Research - AI-Powered Autonomous Research Workflow.json` |
| **Total Nodes** | 17 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

---

#### Build a Financial Documents Assistant using Qdrant and Mistral.ai

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Build a Financial Documents Assistant using Qdrant and Mistral.ai.json` |
| **Total Nodes** | 29 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.localFileTrigger |
| **AI Services** | Mistral |
| **Databases** | Qdrant |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.retrieverVectorStore, @n8n/n8n-nodes-langchain.vectorStoreQdrant, @n8n/n8n-nodes-langchain.chainRetrievalQa, n8n-nodes-base.s... |

**Tags:** `ai-mistral` · `db-qdrant`

---

#### News Extraction

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Scrape and summarize posts of a news site without RSS feed using AI and save them to a NocoDB.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.html, n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.openAi, n8n-nodes-base.code... |

**Tags:** `ai-openai`

---

#### SERPBear analytics template

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Summarize SERPBear data with AI (via Openrouter) and save it to Baserow.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.baserow, n8n-nodes-base.code... |

---

#### Build Your Own Image Search Using AI Object Detection, CDN and ElasticSearchBuild Your Own Image Search Using AI Object Detection, CDN and ElasticSearch

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Build Your Own Image Search Using AI Object Detection, CDN and ElasticSearchBuild Your Own Image Search Using AI Object Detection, CDN and ElasticSearch.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.elasticsearch, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger... |

---

#### Spot Workplace Discrimination Patterns with AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Spot Workplace Discrimination Patterns with AI.json` |
| **Total Nodes** | 38 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.html, n8n-nodes-base.quickChart, @n8n/n8n-nodes-langchain.informationExtractor, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.... |

**Tags:** `ai-openai`

---

#### [2/3] Set up medoids (2 types) for anomaly detection (crops dataset)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Vector Database as a Big Data Analysis Tool for AI Agents [2_3 - anomaly].json` |
| **Total Nodes** | 48 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.code, n8n-nodes-base.merge... |

---

#### Scrape and summarize webpages with AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Scrape and summarize webpages with AI.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoader, n8n-nodes-base.manualTrig... |

**Tags:** `ai-openai`

---

#### Umami analytics template

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Summarize Umami data with AI (via Openrouter) and save it to Baserow.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.baserow, n8n-nodes-base.code... |

---

#### Generate SEO Seed Keywords Using AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Generate SEO Seed Keywords Using AI.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Claude |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatAnthr... |

**Tags:** `ai-claude`

---

#### Visual Regression Testing with Apify and AI Vision Model

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Visual Regression Testing with Apify and AI Vision Model.json` |
| **Total Nodes** | 34 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | Gemini |
| **Databases** | Google Sheets |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, @n8n/n8n-nodes-langchain.... |

**Tags:** `ai-gemini` · `db-google-sheets` · `google-drive`

---

#### Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.localFileTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.ou... |

**Tags:** `ai-openai`

---

#### Intelligent Web Query and Semantic Re-Ranking Flow

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Intelligent Web Query and Semantic Re-Ranking Flow using Brave and Google Gemini.json` |
| **Total Nodes** | 20 |
| **Triggers** | None |
| **AI Services** | Gemini, OpenAI, Claude |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.dateTime, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.o... |

**Tags:** `ai-gemini` · `ai-openai` · `ai-claude`

---

#### [1/3 - anomaly detection] [1/2 - KNN classification] Batch upload dataset to Qdrant (crops dataset)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Vector Database as a Big Data Analysis Tool for AI Agents [1_3 anomaly][1_2 KNN].json` |
| **Total Nodes** | 25 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.googleCloudStorage, n8n-nodes-base.if... |

---

#### Hacker News to Video Template - AlexK1919

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Hacker News to Video Content.json` |
| **Total Nodes** | 48 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | LinkedIn, Twitter, Google Drive, Dropbox |
| **Key Nodes** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.hackerNews, n8n-n... |

**Tags:** `ai-openai` · `linkedin` · `twitter` · `google-drive` · `dropbox`

---

#### Building RAG Chatbot for Movie Recommendations with Qdrant and Open AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Building RAG Chatbot for Movie Recommendations with Qdrant and Open AI.json` |
| **Total Nodes** | 27 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | GitHub |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryBufferWindow, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi... |

**Tags:** `ai-openai` · `db-qdrant` · `github`

---

#### Scrape Trustpilot Reviews with DeepSeek, Analyze Sentiment with OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Scrape Trustpilot Reviews with DeepSeek, Analyze Sentiment with OpenAI.json` |
| **Total Nodes** | 20 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, n8n-nodes-base.manualTrigger..... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Query Perplexity AI from your n8n workflows

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Query Perplexity AI from your n8n workflows.json` |
| **Total Nodes** | 6 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.httpRequest, n8n-nodes-base.manualTrigger, n8n-nodes-base.set, n8n-nodes-base.stickyNote |

---

#### Extract insights & analyse YouTube comments via AI Agent chat

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Extract insights & analyse YouTube comments via AI Agent chat.json` |
| **Total Nodes** | 29 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryPostgresChat, @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8... |

**Tags:** `ai-openai` · `db-postgresql`

---

#### Google analytics template

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Send Google analytics data to A.I. to analyze then save results in Baserow.json` |
| **Total Nodes** | 22 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.googleAnalytics, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.baserow... |

---

#### Customer Insights with Qdrant, Python and Information Extractor

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Customer Insights with Qdrant, Python and Information Extractor.json` |
| **Total Nodes** | 37 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets, Qdrant |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.splitOut, n8n-nodes-base.filter, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.html... |

**Tags:** `ai-openai` · `db-google-sheets` · `db-qdrant`

---

#### Autonomous AI crawler

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Autonomous AI crawler.json` |
| **Total Nodes** | 38 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote... |

**Tags:** `ai-openai` · `db-supabase`

---

#### chrome extension backend with AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Analyze tradingview.com charts with Chrome extension, N8N and OpenAI.json` |
| **Total Nodes** | 5 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.stickyNote, n8n-nodes-base.respondToWebhook, n8n-nodes-base.webhook |

**Tags:** `ai-openai`

---

#### [2/2] KNN classifier (lands dataset)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Vector Database as a Big Data Analysis Tool for AI Agents [2_2 KNN].json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.if, n8n-nodes-base.code, n8n-nodes-base.httpRequest... |

---

#### Survey Insights with Qdrant, Python and Information Extractor

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Survey Insights with Qdrant, Python and Information Extractor.json` |
| **Total Nodes** | 42 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets, Qdrant |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.splitOut, n8n-nodes-base.filter, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.stickyNote.... |

**Tags:** `ai-openai` · `db-google-sheets` · `db-qdrant`

---

#### Build a Tax Code Assistant with Qdrant, Mistral.ai and OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Build a Tax Code Assistant with Qdrant, Mistral.ai and OpenAI.json` |
| **Total Nodes** | 38 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI, Mistral |
| **Databases** | Qdrant |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, @n8n/n8n-nodes-langchain.memoryBufferWindow, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes... |

**Tags:** `ai-openai` · `ai-mistral` · `db-qdrant`

---

#### [3/3] Anomaly detection tool (crops dataset)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Vector Database as a Big Data Analysis Tool for AI Agents [3_3 - anomaly].json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.code, n8n-nodes-base.httpRequest, n8n-nodes-base.set |

---

#### Learn Anything from HN - Get Top Resource Recommendations from Hacker News

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Learn Anything from HN - Get Top Resource Recommendations from Hacker News.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.markdown, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.formTrigger, n8n-nodes-base.hackerNews..... |

**Tags:** `ai-gemini` · `email`

---

#### Selenium Ultimate Scraper Workflow

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Ultimate Scraper Workflow for n8n.json` |
| **Total Nodes** | 63 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai`

---

#### Make OpenAI Citation for File Retrieval RAG

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Make OpenAI Citation for File Retrieval RAG.json` |
| **Total Nodes** | 19 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.cha... |

**Tags:** `ai-openai`

---

#### Enrich Property Inventory Survey with Image Recognition and AI Agent

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Enrich Property Inventory Survey with Image Recognition and AI Agent.json` |
| **Total Nodes** | 29 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.execute... |

**Tags:** `ai-openai` · `db-airtable`

---

#### [3/3] Anomaly detection tool (crops dataset)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Automated Hugging Face Paper Summary Fetching & Categorization Workflow.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.code, n8n-nodes-base.httpRequest, n8n-nodes-base.set |

---

#### Google analytics template

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Send Google analytics data to A.I. to analyze then save results in BaserowSend Google analytics data to A.I. to analyze then save results in Baserow.json` |
| **Total Nodes** | 22 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.googleAnalytics, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.baserow... |

---

#### HN Who is Hiring Scrape

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Hacker News Job Listing Scraper and Parser.json` |
| **Total Nodes** | 20 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.outputParserStructur... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Google Analytics: Weekly Report

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Create a Google Analytics Data Report with AI and sent it to E-Mail and Telegram.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Email, Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.googleAnalytics, n8n-nodes-base.summarize, n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger... |

**Tags:** `ai-openai` · `email` · `telegram`

---

#### Deduplicate Scraping AI Grants for Eligibility using AI

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Deduplicate Scraping AI Grants for Eligibility using AI.json` |
| **Total Nodes** | 24 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, @n8n/n8n-nodes-langchain.lmCha... |

**Tags:** `ai-openai` · `db-airtable` · `gmail`

---

#### Chat with GitHub OpenAPI Specification using RAG (Pinecone and OpenAI)

| Property | Details |
|----------|---------|
| **File Path** | `AI_Research_RAG_and_Data_Analysis/Chat with GitHub API Documentation_ RAG-Powered Chatbot with Pinecone & OpenAI.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Pinecone |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.toolVectorStore, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoade... |

**Tags:** `ai-openai` · `db-pinecone`

---


### Airtable

**Total Workflows:** 5

#### AI Agent for project management and meetings with Airtable and Fireflies

| Property | Details |
|----------|---------|
| **File Path** | `Airtable/AI Agent for project management and meetings with Airtable and Fireflies.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.googleCalendarTool, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChat... |

**Tags:** `ai-openai` · `db-airtable` · `gmail`

---

#### Handling Job Application Submissions with AI and n8n Forms

| Property | Details |
|----------|---------|
| **File Path** | `Airtable/Handling Job Application Submissions with AI and n8n Forms.json` |
| **Total Nodes** | 23 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.form, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base... |

**Tags:** `ai-openai` · `db-airtable`

---

#### AI Agent to chat with Airtable and analyze data

| Property | Details |
|----------|---------|
| **File Path** | `Airtable/AI Agent to chat with Airtable and analyze data.json` |
| **Total Nodes** | 41 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Get Airtable data in Obsidian Notes

| Property | Details |
|----------|---------|
| **File Path** | `Airtable/Get Airtable data via AI and Obsidian Notes.json` |
| **Total Nodes** | 7 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.airtableTool, @n8n/n8n-nodes-langchain.lmCh... |

**Tags:** `ai-openai` · `db-airtable`

---

#### OpenAI Assistant for Hubspot Chat

| Property | Details |
|----------|---------|
| **File Path** | `Airtable/vAssistant for Hubspot Chat using OpenAi and Airtable.json` |
| **Total Nodes** | 34 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.switch, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.if, n8n-nodes-base.code... |

**Tags:** `ai-openai` · `db-airtable`

---


### Database and Storage

**Total Workflows:** 5

#### Supabase Insertion & Upsertion & Retrieval

| Property | Details |
|----------|---------|
| **File Path** | `Database_and_Storage/Supabase Insertion & Upsertion & Retrieval.json` |
| **Total Nodes** | 21 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.retrieverVectorStore, @n8n/n8n-nodes-langchain.vectorStoreSupabase, @n8n/n8n-nodes-langchain.chainRetrievalQa, n8n-nodes-base... |

**Tags:** `ai-openai` · `db-supabase` · `google-drive`

---

#### SQL agent with memory

| Property | Details |
|----------|---------|
| **File Path** | `Database_and_Storage/Talk to your SQLite database with a LangChain AI Agent.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nod... |

**Tags:** `ai-openai`

---

#### Chat with Postgresql Database

| Property | Details |
|----------|---------|
| **File Path** | `Database_and_Storage/Chat with Postgresql Database.json` |
| **Total Nodes** | 11 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai` · `db-postgresql`

---

#### Generate SQL queries from schema only - AI-powered

| Property | Details |
|----------|---------|
| **File Path** | `Database_and_Storage/Generate SQL queries from schema only - AI-powered.json` |
| **Total Nodes** | 29 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | MySQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8... |

**Tags:** `ai-openai` · `db-mysql`

---

#### MongoDB Agent

| Property | Details |
|----------|---------|
| **File Path** | `Database_and_Storage/MongoDB AI Agent - Intelligent Movie Recommendations.json` |
| **Total Nodes** | 8 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | MongoDB |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.mongoDbTool, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n... |

**Tags:** `ai-openai` · `db-mongodb`

---


### Discord

**Total Workflows:** 3

#### Discord AI bot

| Property | Details |
|----------|---------|
| **File Path** | `Discord/Discord AI-powered bot.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Discord |
| **Key Nodes** | n8n-nodes-base.manualTrigger, n8n-nodes-base.switch, n8n-nodes-base.openAi, n8n-nodes-base.noOp, n8n-nodes-base.webhook... |

**Tags:** `ai-openai` · `discord`

---

#### Send daily translated Calvin and Hobbes Comics to Discord

| Property | Details |
|----------|---------|
| **File Path** | `Discord/Send daily translated Calvin and Hobbes Comics to Discord.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Discord |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.scheduleTrigger, @n8n/... |

**Tags:** `ai-openai` · `discord`

---

#### YouTube Videos with AI Summaries on Discord

| Property | Details |
|----------|---------|
| **File Path** | `Discord/Share YouTube Videos with AI Summaries on Discord.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.rssFeedReadTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Discord |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.rssFeedReadTrigger, n8n-nodes-base.extractFromFile, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.httpRequ... |

**Tags:** `ai-openai` · `discord`

---


### Forms and Surveys

**Total Workflows:** 3

#### Conversational Interviews with AI Agents and n8n Forms

| Property | Details |
|----------|---------|
| **File Path** | `Forms_and_Surveys/Conversational Interviews with AI Agents and n8n Forms.json` |
| **Total Nodes** | 40 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | Groq |
| **Databases** | Redis, Google Sheets |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.form, n8n-nodes-base.respondToWebhook, @n8n/n8n-nodes-langchain.memoryManager.... |

**Tags:** `ai-groq` · `db-redis` · `db-google-sheets`

---

#### Email Subscription Service with n8n Forms, Airtable and AI

| Property | Details |
|----------|---------|
| **File Path** | `Forms_and_Surveys/Email Subscription Service with n8n Forms, Airtable and AI.json` |
| **Total Nodes** | 32 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI, Groq |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.executeWorkflow, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBuffe... |

**Tags:** `ai-openai` · `ai-groq` · `db-airtable` · `gmail`

---

#### Qualifying Appointment Requests with AI & n8n Forms

| Property | Details |
|----------|---------|
| **File Path** | `Forms_and_Surveys/Qualifying Appointment Requests with AI & n8n Forms.json` |
| **Total Nodes** | 25 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.googleCalendar, n8n-nodes-base.form, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi..... |

**Tags:** `ai-openai` · `gmail`

---


### Gmail and Email Automation

**Total Workflows:** 20

#### Contact Form Text Classifier for eCommerce

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Modular & Customizable AI-Powered Email Routing_ Text Classifier for eCommerce.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.formTrigger, @n8n/n8n-nodes-langchain.textClassifier, n8n-nodes-base.... |

**Tags:** `ai-openai` · `db-google-sheets` · `email`

---

#### Analyze Suspicious Email Contents with ChatGPT Vision

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Analyze Suspicious Email Contents with ChatGPT Vision.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.microsoftOutlookTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Jira, Gmail |
| **Key Nodes** | n8n-nodes-base.jira, n8n-nodes-base.stickyNote, n8n-nodes-base.microsoftOutlookTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.code... |

**Tags:** `ai-openai` · `jira` · `gmail`

---

#### 📈 Receive Daily Market News from FT.com to your Microsoft outlook inbox

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/📈 Receive Daily Market News from FT.com to your Microsoft outlook inbox.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.scheduleTr... |

**Tags:** `ai-gemini`

---

#### Analyze & Sort Suspicious Email Contents with ChatGPT

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Analyze & Sort Suspicious Email Contents with ChatGPT.json` |
| **Total Nodes** | 25 |
| **Triggers** | n8n-nodes-base.microsoftOutlookTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Jira, Gmail |
| **Key Nodes** | n8n-nodes-base.jira, n8n-nodes-base.stickyNote, n8n-nodes-base.microsoftOutlookTrigger, n8n-nodes-base.convertToFile, @n8n/n8n-nodes-langchain.openAi.... |

**Tags:** `ai-openai` · `jira` · `gmail`

---

#### Summarize emails with A.I. then send to messenger

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Summarize your emails with A.I. (via Openrouter) and send to Line messenger.json` |
| **Total Nodes** | 7 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.httpRequest, n8n-nodes-base.emailReadImap, n8n-nodes-base.stickyNote |

**Tags:** `email`

---

#### Classify lemlist replies using OpenAI and automate reply handling

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Classify lemlist replies using OpenAI and automate reply handling.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.lemlistTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.lemlistTrigger, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.out... |

**Tags:** `ai-openai` · `slack`

---

#### Extract spend details (template)

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Extract spending history from gmail to google sheet.json` |
| **Total Nodes** | 24 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | Groq, Gemini |
| **Databases** | Google Sheets |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.outputParserStructured, @n8n/n8n-nodes-langchain.lmC... |

**Tags:** `ai-groq` · `ai-gemini` · `db-google-sheets` · `gmail`

---

#### Basic Automatic Gmail Email Labelling with OpenAI and Gmail API

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Basic Automatic Gmail Email Labelling with OpenAI and Gmail API.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nod... |

**Tags:** `ai-openai` · `gmail`

---

#### Send specific PDF attachments from Gmail to Google Drive using OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Send specific PDF attachments from Gmail to Google Drive using OpenAI.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive, Gmail |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.readPDF, n8n-nodes-base.openAi, n8n-nodes-base.noOp, n8n-nodes-base.googleDrive... |

**Tags:** `ai-openai` · `google-drive` · `gmail`

---

#### Auto-label incoming Gmail messages with AI nodes

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Auto-label incoming Gmail messages with AI nodes.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-... |

**Tags:** `ai-openai` · `gmail`

---

#### create e-mail responses with fastmail and OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/create e-mail responses with fastmail and OpenAI.json` |
| **Total Nodes** | 11 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.emailReadImap... |

**Tags:** `ai-openai` · `email`

---

#### Auto Categorise Outlook Emails with AI

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Auto Categorise Outlook Emails with AI.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.filter, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote... |

**Tags:** `ai-llama` · `ai-ollama`

---

#### Send a ChatGPT email reply and save responses to Google Sheets

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Send a ChatGPT email reply and save responses to Google Sheets.json` |
| **Total Nodes** | 49 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.html, n8n-nodes-base.stickyNote, n8n-nodes-base.crypto, n8n-nodes-base.switch... |

**Tags:** `ai-openai` · `db-google-sheets` · `gmail`

---

#### Email Summary Agent

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Email Summary Agent.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.gmail, n8n-nodes-base.aggregate |

**Tags:** `ai-openai` · `gmail`

---

#### Effortless Email Management with AI

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Effortless Email Management with AI-Powered Summarization & Review.json` |
| **Total Nodes** | 31 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Email, Google Drive, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatDeepSeek, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.markdown, n8n-node... |

**Tags:** `ai-openai` · `db-qdrant` · `email` · `google-drive` · `gmail`

---

#### Microsoft Outlook AI Email Assistant

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Microsoft Outlook AI Email Assistant with contact support from Monday and Airtable.json` |
| **Total Nodes** | 28 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.mondayCom, @n8n/n8n-nodes-langchain.lmChatOpenAi... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Compose reply draft in Gmail with OpenAI Assistant

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Compose reply draft in Gmail with OpenAI Assistant.json` |
| **Total Nodes** | 23 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.limit, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `gmail`

---

#### Gmail AI auto-responder: create draft replies to incoming emails

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/Gmail AI Auto-Responder_ Create Draft Replies to incoming emails.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.if, n8n-nodes-base.g... |

**Tags:** `ai-openai` · `gmail`

---

#### AI Email processing autoresponder with approval (Yes/No)

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/AI-powered email processing autoresponder and response approval (Yes_No).json` |
| **Total Nodes** | 17 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Email, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-qdrant` · `email` · `gmail`

---

#### Very simple Human in the loop system email with AI e IMAP

| Property | Details |
|----------|---------|
| **File Path** | `Gmail_and_Email_Automation/A Very Simple _Human in the Loop_ Email Response System Using AI and IMAP.json` |
| **Total Nodes** | 16 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Email |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.emailReadIma... |

**Tags:** `ai-openai` · `email`

---


### Google Drive and Google Sheets

**Total Workflows:** 17

#### Flux Dev Image Generation Fal.ai

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Flux Dev Image Generation (Fal.ai) to Google Drive.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.googleDrive, n8n-nodes-base.if, n8n-nodes-base.wait... |

**Tags:** `google-drive`

---

#### template in store

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Upload to Instagram and Tiktok from Google Drive.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.errorTrigger, n8n-nodes-base.googleDriveTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram, Google Drive |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.readBinaryFile, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.googleDrive... |

**Tags:** `ai-openai` · `telegram` · `google-drive`

---

#### Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and Gemini

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/✨ Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and Gemini.json` |
| **Total Nodes** | 29 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | Gemini |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger... |

**Tags:** `ai-gemini` · `db-google-sheets`

---

#### Fine-tuning with OpenAI models

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Automated End-to-End Fine-Tuning of OpenAI Models with Google Drive Integration.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchai... |

**Tags:** `ai-openai` · `google-drive`

---

#### Summarize Google Sheets form feedback via OpenAI's GPT-4

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Summarize Google Sheets form feedback via OpenAI_s GPT-4.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.openAi, n8n-nodes-base.aggregate... |

**Tags:** `ai-openai` · `db-google-sheets` · `gmail`

---

#### Qualify new leads in Google Sheets via OpenAI's GPT-4

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Qualify new leads in Google Sheets via OpenAI_s GPT-4.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.googleSheetsTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.googleSheetsTrigger, n8n-nodes-base.stickyNote, n8n-nodes-base.openAi, n8n-nodes-base.merge, n8n-nodes-base.googleSheets... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Chat with Google Sheet

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Chat with a Google Sheet using AI.json` |
| **Total Nodes** | 19 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.chat... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Build an OpenAI Assistant with Google Drive Integration

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Build an OpenAI Assistant with Google Drive Integration.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-n... |

**Tags:** `ai-openai` · `google-drive`

---

#### Google Doc Summarizer to Google Sheets

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Summarize the New Documents from Google Drive and Save Summary in Google Sheet.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.googleDriveTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.googleDocs, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.toolCalculator, @n8n/n8n-nodes-langchain.openAi, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-google-sheets` · `google-drive`

---

#### AI Logo Sheet Extractor to Airtable

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Extract Information from a Logo Sheet using forms, AI, Google Sheet and Airtable.json` |
| **Total Nodes** | 44 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Remove Advanced Background from Google Drive Images

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Automatic Background Removal for Images in Google Drive.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.googleDriveTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.googleDriveTrigger, n8n-nodes-base.editImage, n8n-nodes-base.googleDrive... |

**Tags:** `google-drive`

---

#### RAG Workflow For Company Documents stored in Google Drive

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/RAG Chatbot for Company Documents using Google Drive and Gemini.json` |
| **Total Nodes** | 18 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.googleDriveTrigger |
| **AI Services** | Gemini |
| **Databases** | Pinecone |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.toolVectorStore, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoade... |

**Tags:** `ai-gemini` · `db-pinecone` · `google-drive`

---

#### AI agent: expense tracker in Google Sheets and n8n chat

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Simple Expense Tracker with n8n Chat, AI Agent and Google Sheets.json` |
| **Total Nodes** | 10 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Blog Automation TEMPLATE

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Author and Publish Blog Posts From Google Sheets.json` |
| **Total Nodes** | 35 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.if... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### AI CV Screening Workflow

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Screen Applicants With AI, notify HR and save them in a Google Sheet.json` |
| **Total Nodes** | 7 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | Gemini |
| **Databases** | Google Sheets |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.formTrigger, n8n-nodes-base.extractFromFile, n8n-nodes-base.gmail, @n8n/n8n-nodes-langchai... |

**Tags:** `ai-gemini` · `db-google-sheets` · `gmail`

---

#### RAG:Context-Aware Chunking | Google Drive to Pinecone via OpenRouter & Gemini

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/RAG_Context-Aware Chunking _ Google Drive to Pinecone via OpenRouter & Gemini.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Gemini |
| **Databases** | Pinecone |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoader, n8n-nodes-base... |

**Tags:** `ai-gemini` · `db-pinecone` · `google-drive`

---

#### Telegram-bot AI Da Nang

| Property | Details |
|----------|---------|
| **File Path** | `Google_Drive_and_Google_Sheets/Chat with your event schedule from Google Sheets in Telegram.json` |
| **Total Nodes** | 23 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.telegramTrigger |
| **AI Services** | None |
| **Databases** | Google Sheets |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langch... |

**Tags:** `db-google-sheets` · `telegram`

---


### HR and Recruitment

**Total Workflows:** 4

#### BambooHR AI-Powered Company Policies and Benefits Chatbot

| Property | Details |
|----------|---------|
| **File Path** | `HR_and_Recruitment/BambooHR AI-Powered Company Policies and Benefits Chatbot.json` |
| **Total Nodes** | 50 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, @n8n/n8n-nodes-langchain.memoryBufferWindow, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-node... |

**Tags:** `ai-openai` · `db-supabase`

---

#### CV Screening with OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `HR_and_Recruitment/CV Screening with OpenAI.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.extractFromFile, n8n-nodes-base.httpRequest, n8n-nodes-base.set |

---

#### HR Job Posting and Evaluation with AI

| Property | Details |
|----------|---------|
| **File Path** | `HR_and_Recruitment/HR Job Posting and Evaluation with AI.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Email, Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.form, n8n-nodes-base.stickyNote, n8n-nodes-base.googleCalendarTool, @n8n/n8n-nodes-langchain.lmChatOpen... |

**Tags:** `ai-openai` · `db-airtable` · `email` · `google-drive`

---

#### HR & IT Helpdesk Chatbot with Audio Transcription

| Property | Details |
|----------|---------|
| **File Path** | `HR_and_Recruitment/HR & IT Helpdesk Chatbot with Audio Transcription.json` |
| **Total Nodes** | 27 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.memoryPostgresChat, n8n-nodes-base.telegram, @n8n/n8n-nodes-langchain.toolVectorStore, n8n-no... |

**Tags:** `ai-openai` · `db-postgresql` · `telegram`

---


### Instagram Twitter Social Media

**Total Workflows:** 10

#### Twitter Virtual AI Influencer

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Twitter Virtual AI Influencer.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Twitter |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.twitter, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `twitter`

---

#### Generate Instagram Content from Top Trends with AI Image Generation

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Generate Instagram Content from Top Trends with AI Image Generation.json` |
| **Total Nodes** | 44 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | Telegram, Facebook |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.facebookGraphApi, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.postgres... |

**Tags:** `ai-openai` · `db-postgresql` · `telegram` · `facebook`

---

#### Post New YouTube Videos to X

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Post New YouTube Videos to X.json` |
| **Total Nodes** | 6 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Twitter |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.youTube, n8n-nodes-base.twitter |

**Tags:** `ai-openai` · `twitter`

---

#### Create dynamic Twitter profile banner

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Create dynamic Twitter profile banner.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.manualTrigger, n8n-nodes-base.editImage, n8n-nodes-base.merge, n8n-nodes-base.itemLists, n8n-nodes-base.function... |

---

#### InstaTest

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/AI agent for Instagram DM_inbox. Manychat + Open AI integration.json` |
| **Total Nodes** | 11 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-node... |

**Tags:** `ai-openai`

---

#### Speed Up Social Media Banners With BannerBear.com

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Speed Up Social Media Banners With BannerBear.com.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Discord |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.bannerbear, n8n-nodes-base.formTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.httpRequest... |

**Tags:** `ai-openai` · `discord`

---

#### Update Twitter banner using HTTP request

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Update Twitter banner using HTTP request.json` |
| **Total Nodes** | 4 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.manualTrigger, n8n-nodes-base.start, n8n-nodes-base.httpRequest |

---

#### Social Media Analysis and Automated Email Generation

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Social Media Analysis and Automated Email Generation.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.googleSheetsTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.googleSheetsTrigger, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured,... |

**Tags:** `ai-openai` · `db-google-sheets` · `email`

---

#### Reddit AI digest

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/Reddit AI digest.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.reddit, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.openAi, n8n-nodes-base.if... |

**Tags:** `ai-openai`

---

#### OpenAI-powered tweet generator

| Property | Details |
|----------|---------|
| **File Path** | `Instagram_Twitter_Social_Media/OpenAI-powered tweet generator.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.manualTrigger, n8n-nodes-base.functionItem, n8n-nodes-base.httpRequest, n8n-nodes-base.set, n8n-nodes-base.airtable |

**Tags:** `db-airtable`

---


### Notion

**Total Workflows:** 9

#### Automate LinkedIn Posts with AI

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Automate LinkedIn Outreach with Notion and OpenAI.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Notion |
| **Integrations** | LinkedIn |
| **Key Nodes** | n8n-nodes-base.notion, n8n-nodes-base.stickyNote, n8n-nodes-base.linkedIn, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `db-notion` · `linkedin`

---

#### Prod: Notion to Vector Store - Dimension 768

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Notion to Pinecone Vector Store Integration.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.notionTrigger |
| **AI Services** | Gemini |
| **Databases** | Notion, Pinecone |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.notion, n8n-nodes-base.filter, n8n-nodes-base.notionTrigger, @n8n/n8n-nodes-langchain.documentDefaultDataLoader, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-gemini` · `db-notion` · `db-pinecone`

---

#### Store Notion's Pages as Vector Documents into Supabase with OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Store Notion_s Pages as Vector Documents into Supabase with OpenAI.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.notionTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase, Notion |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.notion, n8n-nodes-base.filter, n8n-nodes-base.notionTrigger, @n8n/n8n-nodes-langchain.vectorStoreSupabase, n8n-nodes-base.stickyNote... |

**Tags:** `ai-openai` · `db-supabase` · `db-notion`

---

#### RAG on living data

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Upsert huge documents in a vector store with Supabase and Notion.json` |
| **Total Nodes** | 34 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.notionTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase, Notion |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.notion, @n8n/n8n-nodes-langchain.retrieverVectorStore, n8n-nodes-base.notionTrigger, @n8n/n8n-nodes-langchain.vectorStoreSupabase, @n8n... |

**Tags:** `ai-openai` · `db-supabase` · `db-notion`

---

#### Notion knowledge base AI assistant

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Notion knowledge base AI assistant.json` |
| **Total Nodes** | 12 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Notion |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.notion, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchai... |

**Tags:** `ai-openai` · `db-notion`

---

#### Notion AI Assistant Generator

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Notion AI Assistant Generator.json` |
| **Total Nodes** | 24 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | Claude |
| **Databases** | Notion |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.notion, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.outpu... |

**Tags:** `ai-claude` · `db-notion`

---

#### mails2notion V2

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Turn Emails into AI-Enhanced Tasks in Notion (Multi-User Support) with Gmail, Airtable and Softr.json` |
| **Total Nodes** | 38 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outp... |

**Tags:** `ai-openai` · `db-airtable` · `gmail`

---

#### Hugging Face to Notion

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Analyse papers from Hugging Face with AI and store them in Notion.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Notion |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.notion, n8n-nodes-base.html, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `db-notion`

---

#### Add positive feedback messages to a table in Notion

| Property | Details |
|----------|---------|
| **File Path** | `Notion/Add positive feedback messages to a table in Notion.json` |
| **Total Nodes** | 6 |
| **Triggers** | n8n-nodes-base.typeformTrigger |
| **AI Services** | None |
| **Databases** | Notion |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.notion, n8n-nodes-base.googleCloudNaturalLanguage, n8n-nodes-base.if, n8n-nodes-base.slack, n8n-nodes-base.typeformTrigger... |

**Tags:** `db-notion` · `slack`

---


### OpenAI and LLMs

**Total Workflows:** 79

#### AI chat with any data source (using the n8n workflow tool)

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI chat with any data source (using the n8n workflow tool).json` |
| **Total Nodes** | 12 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-node... |

**Tags:** `ai-openai`

---

#### Content to 9:16 Aspect Image Generator v1

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Generate 9_16 Images from Content and Brand Guidelines.json` |
| **Total Nodes** | 39 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.removeDuplicates... |

**Tags:** `ai-openai` · `db-airtable`

---

#### FLUX-fill standalone

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🎨 Interactive Image Editor with FLUX.1 Fill Tool for Inpainting.json` |
| **Total Nodes** | 18 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.html, n8n-nodes-base.stickyNote, n8n-nodes-base.noOp, n8n-nodes-base.webhook... |

---

#### 🐋DeepSeek V3 Chat & R1 Reasoning Quick Start

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🐋DeepSeek V3 Chat & R1 Reasoning Quick Start.json` |
| **Total Nodes** | 15 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI, Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8... |

**Tags:** `ai-openai` · `ai-llama` · `ai-ollama`

---

#### AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-Generated Summary Block for WordPress Posts.json` |
| **Total Nodes** | 32 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | WordPress, Slack |
| **Key Nodes** | n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.dateTime, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi... |

**Tags:** `ai-openai` · `db-google-sheets` · `wordpress` · `slack`

---

#### Query n8n Credentials with AI SQL Agent

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Query n8n Credentials with AI SQL Agent.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.n8n, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, n8n-nodes-base.manualTrigg... |

**Tags:** `ai-openai`

---

#### Load Prompts from Github Repo and auto populate n8n expressions

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Fetch Dynamic Prompts from GitHub and Auto-Populate n8n Expressions in Prompt.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | GitHub |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.stopAnd... |

**Tags:** `ai-llama` · `ai-ollama` · `github`

---

#### OpenAI Assistant workflow: uploa file, create an Assistant, chat with it!

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/OpenAI Assistant workflow_ upload file, create an Assistant, chat with it!.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.googleD... |

**Tags:** `ai-openai` · `google-drive`

---

#### Automate Customer Support Issue Resolution using AI Text Classifier

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Automate Customer Support Issue Resolution using AI Text Classifier.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Notion |
| **Integrations** | Jira, Slack |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.executeWorkflow, n8n-nodes-base.jira, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi.... |

**Tags:** `ai-openai` · `db-notion` · `jira` · `slack`

---

#### AI Agent To Chat With Files In Supabase Storage

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent To Chat With Files In Supabase Storage.json` |
| **Total Nodes** | 33 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Supabase |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.toolVectorStore, @n8n/n8n-nodes-langchain.vectorStoreSupabase, n8n-nodes-base.supabase, n8n-n... |

**Tags:** `ai-openai` · `db-supabase`

---

#### AI Social Media Caption Creator

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Social Media Caption Creator creates social media post captions in Airtable.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.airtableTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nod... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Narrating over a Video using Multimodal AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Narrating over a Video using Multimodal AI.json` |
| **Total Nodes** | 21 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.manualTrigger, n8n-nodes-base.convertToFile.... |

**Tags:** `ai-openai` · `google-drive`

---

#### AI Agent with Ollama for current weather and wiki

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent with Ollama for current weather and wiki.json` |
| **Total Nodes** | 10 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.stickyNote, @n8n/n8n... |

**Tags:** `ai-llama` · `ai-ollama`

---

#### AI Agent to chat with Supabase_PostgreSQL DB

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent to chat with Supabase_PostgreSQL DB.json` |
| **Total Nodes** | 11 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base... |

**Tags:** `ai-openai` · `db-postgresql`

---

#### Generate audio from text using OpenAI - text-to-speech Workflow

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Generate audio from text using OpenAI and Webhook _ Text to Speech Workflow.json` |
| **Total Nodes** | 5 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.webhook, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote |

**Tags:** `ai-openai`

---

#### Actioning Your Meeting Next Steps using Transcripts and AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Actioning Your Meeting Next Steps using Transcripts and AI.json` |
| **Total Nodes** | 28 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.googleCalendar, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpen... |

**Tags:** `ai-openai` · `google-drive`

---

#### Ask a human

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Ask a human for help when the AI doesn_t know the answer.json` |
| **Total Nodes** | 17 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai` · `slack`

---

#### Daily Podcast Summary

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Daily Podcast Summary.json` |
| **Total Nodes** | 21 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.openAi... |

**Tags:** `ai-openai` · `gmail`

---

#### AI Agent : Google calendar assistant using OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent _ Google calendar assistant using OpenAI.json` |
| **Total Nodes** | 13 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai`

---

#### AI web researcher for sales

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI web researcher for sales.json` |
| **Total Nodes** | 22 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Chat with OpenAI Assistant (by adding a memory)

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Chat with OpenAI Assistant (by adding a memory).json` |
| **Total Nodes** | 14 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryManager, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, ... |

**Tags:** `ai-openai`

---

#### Extract personal data with a self-hosted LLM Mistral NeMo

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Extract personal data with self-hosted LLM Mistral NeMo.json` |
| **Total Nodes** | 13 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.outputParserStructure... |

**Tags:** `ai-llama` · `ai-ollama`

---

#### Generate Text-to-Speech Using Elevenlabs via API

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Generate Text-to-Speech Using Elevenlabs via API.json` |
| **Total Nodes** | 6 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.if, n8n-nodes-base.webhook, n8n-nodes-base.httpRequest |

---

#### AI Voice Chat using Webhook, Memory Manager, OpenAI, Google Gemini & ElevenLabs

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Voice Chat using Webhook, Memory Manager, OpenAI, Google Gemini & ElevenLabs.json` |
| **Total Nodes** | 15 |
| **Triggers** | None |
| **AI Services** | OpenAI, Gemini |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, @n8n/n8n-nodes-langchain.memoryManager, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/... |

**Tags:** `ai-openai` · `ai-gemini`

---

#### ⚡AI-Powered YouTube Video Summarization & Analysis

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/⚡AI-Powered YouTube Video Summarization & Analysis.json` |
| **Total Nodes** | 12 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.telegram, n8n-nodes-base.respondToWebhook, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.youTube... |

**Tags:** `ai-openai` · `telegram`

---

#### Transform Image to Lego Style Using Line and Dall-E

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Transform Image to Lego Style Using Line and Dall-E.json` |
| **Total Nodes** | 5 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.httpRequest, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.webhook |

**Tags:** `ai-openai`

---

#### Automate Image Validation Tasks using AI Vision

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Automate Image Validation Tasks using AI Vision.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.outputParserStructured, @n8n/n8n-nodes-lang... |

**Tags:** `ai-gemini` · `google-drive`

---

#### Flux AI Image Generator

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Flux AI Image Generator.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.s3, n8n-nodes-base.formTrigger, n8n-nodes-base.switch... |

---

#### 🤖🧑‍💻 AI Agent for Top n8n Creators Leaderboard Reporting

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🤖🧑_💻 AI Agent for Top n8n Creators Leaderboard Reporting.json` |
| **Total Nodes** | 49 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI, Gemini |
| **Databases** | None |
| **Integrations** | Telegram, Google Drive, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.googleDrive, @n8n/n8n-nodes-langchain.toolWorkflow, n8n-nodes-base.merge, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `ai-gemini` · `telegram` · `google-drive` · `gmail`

---

#### Organise Your Local File Directories With AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Organise Your Local File Directories With AI.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.localFileTrigger |
| **AI Services** | Mistral |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.executeCommand, @n8n/n8n-nodes-lan... |

**Tags:** `ai-mistral`

---

#### Voice RAG Chatbot with ElevenLabs and OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Voice Chatbot with ElevenLabs & OpenAI for Customer Service and Restaurants.json` |
| **Total Nodes** | 23 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.toolVectorStore, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.respondToWebhook,... |

**Tags:** `ai-openai` · `db-qdrant` · `google-drive`

---

#### Daily meetings summarization with Gemini AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Daily meetings summarization with Gemini AI.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.googleCalendarTool, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-b... |

**Tags:** `ai-gemini` · `slack`

---

#### Testing Mulitple Local LLM with LM Studio

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🚀 Local Multi-LLM Testing & Performance Tracker.json` |
| **Total Nodes** | 21 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.dateTime, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.lmChatOpen... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Translate audio using AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Translate audio using AI.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.manualTrigger, n8n-nodes-base.httpRequest, @n8n/n8n-nodes-langchain.c... |

**Tags:** `ai-openai`

---

#### AI-Powered Candidate Shortlisting Automation for ERPNext

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-Powered Candidate Shortlisting Automation for ERPNext.json` |
| **Total Nodes** | 39 |
| **Triggers** | None |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | WhatsApp |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.switch, n8n-nodes-base.extractF... |

**Tags:** `ai-gemini` · `whatsapp`

---

#### Stock Q&A Workflow

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Crew to Automate Fundamental Stock Analysis - Q&A Workflow.json` |
| **Total Nodes** | 17 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, @n8n/n8n-nodes-langchain.documentBinaryInputLoader, @n8n/n8n-nodes-langchain.retrieverVectorStore, n8n-nod... |

**Tags:** `ai-openai` · `db-qdrant` · `google-drive`

---

#### Email AI Auto-responder. Summerize and send email

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-Powered Email Automation for Business_ Summarize & Respond with RAG.json` |
| **Total Nodes** | 26 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Email, Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-qdrant` · `email` · `google-drive`

---

#### AI Data Extraction with Dynamic Prompts and Baserow

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Data Extraction with Dynamic Prompts and Baserow.json` |
| **Total Nodes** | 45 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.switch... |

**Tags:** `ai-openai`

---

#### Text to Speech (OpenAI)

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Convert text to speech with OpenAI.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.httpRequest, n8n-nodes-base.manualTrigger, n8n-nodes-base.set, n8n-nodes-base.stickyNote |

---

#### Create a Branded AI-Powered Website Chatbot

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Create a Branded AI-Powered Website Chatbot.json` |
| **Total Nodes** | 24 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-node... |

**Tags:** `ai-openai`

---

#### Podcast Digest

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI_ Summarize podcast episode and enhance using Wikipedia.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `gmail`

---

#### Social Media AI Agent - Telegram

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-Powered Social Media Amplifier.json` |
| **Total Nodes** | 26 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | LinkedIn, Telegram, Twitter |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.telegram, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, n8n-nodes-base.linkedIn... |

**Tags:** `ai-openai` · `db-airtable` · `linkedin` · `telegram` · `twitter`

---

#### AI Data Extraction with Dynamic Prompts and Airtable

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Data Extraction with Dynamic Prompts and Airtable.json` |
| **Total Nodes** | 51 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.manualTrigger, n8n-nodes-base.switch... |

**Tags:** `ai-openai` · `db-airtable`

---

#### HR-focused automation pipeline with AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Automated HR Workflow for CV Analysis and Candidate Evaluation.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParser... |

**Tags:** `ai-openai` · `db-google-sheets` · `google-drive`

---

#### AI chatbot that can search the web

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI chatbot that can search the web.json` |
| **Total Nodes** | 9 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n... |

**Tags:** `ai-openai`

---

#### Docsify example

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/📚 Auto-generate documentation for n8n workflows with GPT and Docsify.json` |
| **Total Nodes** | 60 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.switch, n8n-nodes-base.if, n8n-nodes-base.merge... |

**Tags:** `ai-openai`

---

#### Enrich FAQ sections on your website pages at scale with AI

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Enrich FAQ sections on your website pages at scale with AI.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | WordPress, Google Drive |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.strapi, n8n-nodes-base.manualTrigger... |

**Tags:** `ai-openai` · `db-google-sheets` · `wordpress` · `google-drive`

---

#### modelo do chatbot

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Chat Assistant (OpenAI assistant) with Postgres Memory And API Calling Capabalities.json` |
| **Total Nodes** | 12 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL, MySQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryPostgresChat, n8n-nodes-base.stickyNote, n8n-nodes-base.mySqlTool, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes... |

**Tags:** `ai-openai` · `db-postgresql` · `db-mysql`

---

#### AI Fitness Coach Strava Data Analysis and Personalized Training Insights

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Fitness Coach Strava Data Analysis and Personalized Training Insights.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.stravaTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | WhatsApp, Email, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.stravaTrigger, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.c... |

**Tags:** `ai-gemini` · `whatsapp` · `email` · `gmail`

---

#### Agent with custom HTTP Request

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI agent that can scrape webpages.json` |
| **Total Nodes** | 20 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai`

---

#### OpenAI Assistant with custom n8n tools

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/OpenAI assistant with custom tools.json` |
| **Total Nodes** | 14 |
| **Triggers** | @n8n/n8n-nodes-langchain.manualChatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.manualChatTrigger, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAiAssistant, n8n-nodes-base.executeWorkflowTrigger... |

**Tags:** `ai-openai`

---

#### [AI/LangChain] Output Parser 4

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Force AI to use a specific output format.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.outputParserStructured, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/... |

**Tags:** `ai-openai`

---

#### Generating Image Embeddings via Textual Summarisation

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Generating Image Embeddings via Textual Summarisation.json` |
| **Total Nodes** | 22 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoader, n8n-nodes-base.manualTrigger, n8n-nodes-base.editImage, @n8n/n8n-nodes-... |

**Tags:** `ai-openai` · `google-drive`

---

#### AI Agent to chat with you Search Console Data, using OpenAI and Postgres

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent to chat with you Search Console Data, using OpenAI and Postgres.json` |
| **Total Nodes** | 30 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryPostgresChat, @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-node... |

**Tags:** `ai-openai` · `db-postgresql`

---

#### Use any LLM-Model via OpenRouter

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Use OpenRouter in n8n versions _1.78.json` |
| **Total Nodes** | 8 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai`

---

#### Chat with local LLMs using n8n and Ollama

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Chat with local LLMs using n8n and Ollama.json` |
| **Total Nodes** | 5 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.chainLlm, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.stickyNote |

**Tags:** `ai-llama` · `ai-ollama`

---

#### OpenAI-model-examples

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/OpenAI examples_ ChatGPT, DALLE-2, Whisper-1 – 5-in-1.json` |
| **Total Nodes** | 27 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.html, n8n-nodes-base.stickyNote, n8n-nodes-base.readBinaryFiles, n8n-nodes-base.manualTrigger, n8n-nodes-base.openAi... |

**Tags:** `ai-openai`

---

#### Detect hallucinations using specialised Ollama model bespoke-minicheck

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Detect hallucinations using specialised Ollama model bespoke-minicheck.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger... |

**Tags:** `ai-llama` · `ai-ollama`

---

#### RAG Workflow For Stock Earnings Report Analysis

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-Powered RAG Workflow For Stock Earnings Report Analysis.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI, Gemini |
| **Databases** | Google Sheets, Pinecone |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.googleDocs, @n8n/n8n-nodes-langchain.toolVectorStore, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `ai-gemini` · `db-google-sheets` · `db-pinecone` · `google-drive`

---

#### LangChain - Example - Workflow Retriever

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI_ Ask questions about any data source (using the n8n workflow retriever).json` |
| **Total Nodes** | 7 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.chainRetrievalQa, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-no... |

**Tags:** `ai-openai`

---

#### 🗨️Ollama Chat

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🔐🦙🤖 Private & Local Ollama Self-Hosted AI Assistant.json` |
| **Total Nodes** | 14 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.lmOllama, @n8n/n8n-nodes-langchain.chainLlm, n8n-nodes-base.... |

**Tags:** `ai-llama` · `ai-ollama`

---

#### LangChain - Example - Code Node Example

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Custom LangChain agent written in JavaScript.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmOpenAi, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.l... |

**Tags:** `ai-openai`

---

#### Complete Youtube

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Youtube Trend Finder Based On Niche.json` |
| **Total Nodes** | 15 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai`

---

#### Automate Your RFP Process with OpenAI Assistants

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Automate Your RFP Process with OpenAI Assistants.json` |
| **Total Nodes** | 23 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack, Gmail |
| **Key Nodes** | n8n-nodes-base.googleDocs, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.extractFromFile, @n8n/n8n-nodes-langchain.... |

**Tags:** `ai-openai` · `slack` · `gmail`

---

#### OpenAI Personal Shopper with RAG and WooCommerce

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Personal Shopper Chatbot for WooCommerce with RAG using Google Drive and openAI.json` |
| **Total Nodes** | 25 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.toolVectorStore, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.stickyNote, @n8n/... |

**Tags:** `ai-openai` · `db-qdrant` · `google-drive`

---

#### AI Customer feedback sentiment analysis

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Customer feedback sentiment analysis.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.formTrigger, n8n-nodes-base.openAi, n8n-nodes-base.merge, n8n-nodes-base.googleSheets |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Dynamically generate HTML page from user request using OpenAI Structured Output

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Dynamically generate a webpage from user request using OpenAI Structured Output.json` |
| **Total Nodes** | 7 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.webhook... |

**Tags:** `ai-openai`

---

#### Advanced AI Demo (Presented at AI Developers #14 meetup)

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Advanced AI Demo (Presented at AI Developers #14 meetup).json` |
| **Total Nodes** | 39 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI, Claude |
| **Databases** | Pinecone |
| **Integrations** | Slack, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.vec... |

**Tags:** `ai-openai` · `ai-claude` · `db-pinecone` · `slack` · `gmail`

---

#### Summarize YouTube Videos from Transcript

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Summarize YouTube Videos from Transcript.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chainSummarization, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.formTrigger, n8n-nodes-b... |

**Tags:** `ai-openai`

---

#### Calendar_scheduling

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Suggest meeting slots using AI.json` |
| **Total Nodes** | 21 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.filter, n8n-nodes-base.googleCalendar, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi... |

**Tags:** `ai-openai` · `gmail`

---

#### AI Agent for realtime insights on meetings

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Agent for realtime insights on meetings.json` |
| **Total Nodes** | 19 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL, Supabase |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.postgres, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.if, n8n-nodes-base.postgresTool... |

**Tags:** `ai-openai` · `db-postgresql` · `db-supabase`

---

#### Proxmox AI Agent with n8n and Generative AI Integration

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Proxmox AI Agent with n8n and Generative AI Integration.json` |
| **Total Nodes** | 35 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.telegramTrigger, n8n-nodes-base.gmailTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Telegram, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, @n8n/n8n... |

**Tags:** `ai-gemini` · `telegram` · `gmail`

---

#### AI-powered WooCommerce Support-Agent

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI-powered WooCommerce Support-Agent.json` |
| **Total Nodes** | 40 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBu... |

**Tags:** `ai-openai`

---

#### Easy Image Captioning with Gemini 1.5 Pro

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Easy Image Captioning with Gemini 1.5 Pro.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, @n8n/n8n-nodes-langchain.outputParserStructured,... |

**Tags:** `ai-gemini`

---

#### 🔥📈🤖 AI Agent for n8n Creators Leaderboard - Find Popular Workflows

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/🔥📈🤖 AI Agent for n8n Creators Leaderboard - Find Popular Workflows.json` |
| **Total Nodes** | 43 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI, Llama, Ollama |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOllama, n8n-nodes-base.filter, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote... |

**Tags:** `ai-openai` · `ai-llama` · `ai-ollama`

---

#### AI agent chat

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI agent chat.json` |
| **Total Nodes** | 5 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.chatTrigg... |

**Tags:** `ai-openai`

---

#### AI Powered Web Scraping with Jina, Google Sheets and OpenAI _ the EASY way

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/AI Powered Web Scraping with Jina, Google Sheets and OpenAI _ the EASY way.json` |
| **Total Nodes** | 7 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langch... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### Image Generation API

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Configure your own Image Creation API Using OpenAI DALLE-3.json` |
| **Total Nodes** | 7 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.stickyNote, n8n-nodes-base.respondToWebhook, n8n-nodes-base.webhook |

**Tags:** `ai-openai`

---

#### Prompt-based Object Detection with Gemini 2.0

| Property | Details |
|----------|---------|
| **File Path** | `OpenAI_and_LLMs/Prompt-based Object Detection with Gemini 2.0.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.editImage, n8n-nodes-base.code, n8n-nodes-base.httpRequest... |

---


### Other Integrations and Use Cases

**Total Workflows:** 29

#### KB Tool - Confluence Knowledge Base

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/KB Tool - Confluence Knowledge Base.json` |
| **Total Nodes** | 7 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.httpRequest, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.set, n8n-nodes-base.stickyNote |

---

#### Handling Appointment Leads and Follow-up With Twilio, Cal.com and AI

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Handling Appointment Leads and Follow-up With Twilio, Cal.com and AI.json` |
| **Total Nodes** | 36 |
| **Triggers** | n8n-nodes-base.scheduleTrigger, n8n-nodes-base.twilioTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.twilioTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-airtable`

---

#### Automate Pinterest Analysis & AI-Powered Content Suggestions With Pinterest API

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Automate Pinterest Analysis & AI-Powered Content Suggestions With Pinterest API.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.airtableTool, @n8n/n8n-nodes-langchai... |

**Tags:** `ai-openai` · `db-airtable` · `gmail`

---

#### Create, update, and get a profile in Humantic AI

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Create, update, and get a profile in Humantic AI.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.manualTrigger, n8n-nodes-base.humanticAi, n8n-nodes-base.httpRequest |

---

#### Zoom AI Meeting Assistant

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Zoom AI Meeting Assistant creates mail summary, ClickUp tasks and follow-up call.json` |
| **Total Nodes** | 24 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Email |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.microsoftOutlookTool, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.manualTrigger, n8n-nodes-base.clickU... |

**Tags:** `ai-openai` · `email`

---

#### Enhance Customer Chat by Buffering Messages with Twilio and Redis

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Enhance Customer Chat by Buffering Messages with Twilio and Redis.json` |
| **Total Nodes** | 18 |
| **Triggers** | n8n-nodes-base.twilioTrigger |
| **AI Services** | OpenAI |
| **Databases** | Redis |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.memoryManager, n8n-nodes-base.twilioTrigger, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8... |

**Tags:** `ai-openai` · `db-redis`

---

#### Siri AI Agent_ Apple Shortcuts powered voice template

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Siri AI Agent_ Apple Shortcuts powered voice template.json` |
| **Total Nodes** | 7 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.webh... |

**Tags:** `ai-openai`

---

#### Classify new bugs in Linear with OpenAI_s GPT-4 and move them to the right team

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Classify new bugs in Linear with OpenAI_s GPT-4 and move them to the right team.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.linearTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.if, n8n-nodes-base.linearTrigger... |

**Tags:** `ai-openai` · `slack`

---

#### Monthly Spotify Track Archiving and Playlist Classification

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Monthly Spotify Track Archiving and Playlist Classification.json` |
| **Total Nodes** | 37 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | Claude |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.scheduleTri... |

**Tags:** `ai-claude` · `db-google-sheets`

---

#### Bitrix24 Chatbot Application Workflow example with Webhook Integration

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Bitrix24 Chatbot Application Workflow example with Webhook Integration.json` |
| **Total Nodes** | 13 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.switch, n8n-nodes-base.noOp, n8n-nodes-base.if, n8n-nodes-base.webhook... |

---

#### Introduction to the HTTP Tool

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Introduction to the HTTP Tool.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai`

---

#### get_a_web_page

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Using External Workflows as Tools in n8n.json` |
| **Total Nodes** | 4 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.httpRequest, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.set, n8n-nodes-base.stickyNote |

---

#### Visualize your SQL Agent queries with OpenAI and Quickchart.io

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Visualize your SQL Agent queries with OpenAI and Quickchart.io.json` |
| **Total Nodes** | 19 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.executeWorkflow, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes... |

**Tags:** `ai-openai`

---

#### Automate SIEM Alert Enrichment with MITRE ATT&CK, Qdrant & Zendesk in n8n

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Automate SIEM Alert Enrichment with MITRE ATT&CK, Qdrant & Zendesk in n8n.json` |
| **Total Nodes** | 26 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langcha... |

**Tags:** `ai-openai` · `db-qdrant` · `google-drive`

---

#### Printify Automation - Update Title and Description - AlexK1919

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Optimize & Update Printify Title and Description Workflow.json` |
| **Total Nodes** | 26 |
| **Triggers** | n8n-nodes-base.googleSheetsTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.googleSheetsTrigger, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.set... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### UTM Link Creator & QR Code Generator with Scheduled Google Analytics Reports

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/UTM Link Creator & QR Code Generator with Scheduled Google Analytics Reports.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nod... |

**Tags:** `ai-openai` · `db-airtable` · `gmail`

---

#### Obsidian Notes Read Aloud: Available as a Podcast Feed

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Obsidian Notes Read Aloud using AI_ Available as a Podcast Feed.json` |
| **Total Nodes** | 23 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.code, n8n-nodes-base.aggregate... |

**Tags:** `ai-openai` · `db-google-sheets`

---

#### API Schema Extractor

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/API Schema Extractor.json` |
| **Total Nodes** | 88 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | Gemini |
| **Databases** | Google Sheets, Qdrant |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.manualTrigger, n8n-nodes-base.removeDuplicates, n8n-nodes-base.switch, n8n-nodes-base.googleDrive... |

**Tags:** `ai-gemini` · `db-google-sheets` · `db-qdrant` · `google-drive`

---

#### ChatGPT Automatic Code Review in Gitlab MR

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/ChatGPT Automatic Code Review in Gitlab MR.json` |
| **Total Nodes** | 14 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.if, n8n-nodes-base.code... |

**Tags:** `ai-openai`

---

#### Integrating AI with Open-Meteo API for Enhanced Weather Forecasting

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Integrating AI with Open-Meteo API for Enhanced Weather Forecasting.json` |
| **Total Nodes** | 12 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.chatTrigger, @n8n/n8n... |

**Tags:** `ai-openai`

---

#### Use AI to organize your Todoist Inbox

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Use AI to organize your Todoist Inbox.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.filter, n8n-nodes-base.todoist, n8n-nodes-base.stickyNote, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai`

---

#### Qualify replies from Pipedrive persons with AI

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Qualify replies from Pipedrive persons with AI.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.pipedrive, n8n-nodes-base.openAi, n8n-nodes-base.if, n8n-nodes-base.code... |

**Tags:** `ai-openai` · `gmail`

---

#### Text automations using Apple Shortcuts

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Text automations using Apple Shortcuts.json` |
| **Total Nodes** | 10 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.switch, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.webhook |

**Tags:** `ai-openai`

---

#### LINE Assistant with Google Calendar and Gmail Integration

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/LINE Assistant with Google Calendar and Gmail Integration.json` |
| **Total Nodes** | 14 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.googleCalendarTool, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatOpenAi,... |

**Tags:** `ai-openai` · `gmail`

---

#### Analyze Screenshots with AI

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Automate Screenshots with URLbox & Analyze them with AI.json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.merge, n8n-nodes-base.httpRequest... |

**Tags:** `ai-openai`

---

#### Analyze feedback using AWS Comprehend and send it to a Mattermost channel

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Analyze feedback using AWS Comprehend and send it to a Mattermost channel.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.typeformTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.noOp, n8n-nodes-base.if, n8n-nodes-base.typeformTrigger, n8n-nodes-base.mattermost, n8n-nodes-base.awsComprehend |

---

#### Analyze the sentiment of feedback and send a message on Mattermost

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Analyze feedback and send a message on Mattermost.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.typeformTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.noOp, n8n-nodes-base.googleCloudNaturalLanguage, n8n-nodes-base.if, n8n-nodes-base.typeformTrigger, n8n-nodes-base.mattermost |

---

#### Automate testimonials in Strapi with n8n

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Automate testimonials in Strapi with n8n.json` |
| **Total Nodes** | 14 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Twitter |
| **Key Nodes** | n8n-nodes-base.strapi, n8n-nodes-base.twitter, n8n-nodes-base.if, n8n-nodes-base.googleCloudNaturalLanguage, n8n-nodes-base.merge... |

**Tags:** `twitter`

---

#### Hacker News Throwback Machine - See What Was Hot on This Day, Every Year!

| Property | Details |
|----------|---------|
| **File Path** | `Other_Integrations_and_Use_Cases/Hacker News Throwback Machine - See What Was Hot on This Day, Every Year!.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.telegram, n8n-nodes-base.html, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.scheduleTrigger... |

**Tags:** `ai-gemini` · `telegram`

---


### PDF and Document Processing

**Total Workflows:** 16

#### Extract text from PDF and image using Vertex AI (Gemini) into CSV

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Extract text from PDF and image using Vertex AI (Gemini) into CSV.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.googleDriveTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n8n-nodes-base.convertToFile, n8n-nodes-base.extractFromFile, n8n-nodes-base.s... |

**Tags:** `ai-gemini` · `google-drive`

---

#### ETL pipeline

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/ETL pipeline for text processing.json` |
| **Total Nodes** | 9 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | PostgreSQL, MongoDB |
| **Integrations** | Twitter, Slack |
| **Key Nodes** | n8n-nodes-base.postgres, n8n-nodes-base.mongoDb, n8n-nodes-base.twitter, n8n-nodes-base.noOp, n8n-nodes-base.if... |

**Tags:** `db-postgresql` · `db-mongodb` · `twitter` · `slack`

---

#### CV Resume PDF Parsing with Multimodal Vision AI

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/CV Resume PDF Parsing with Multimodal Vision AI.json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.outputParserStructured, @n8n/n8n-nodes-langchain.lmChatGoogleGemini,... |

**Tags:** `ai-gemini` · `google-drive`

---

#### Whisper Transkription copy

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Transcribe Audio Files, Summarize with GPT-4, and Store in Notion.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.googleDriveTrigger |
| **AI Services** | OpenAI |
| **Databases** | Notion |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.notion, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.googleDrive, n8n-nodes-base.googleDriveTrigger |

**Tags:** `ai-openai` · `db-notion` · `google-drive`

---

#### Invoice data extraction with LlamaParse and OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Invoice data extraction with LlamaParse and OpenAI.json` |
| **Total Nodes** | 26 |
| **Triggers** | n8n-nodes-base.gmailTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.lmOpenAi, n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base... |

**Tags:** `ai-openai` · `db-google-sheets` · `gmail`

---

#### Image to license plate number

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Extract license plate number from image uploaded via an n8n form.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.form, @n8n/n8n-nodes-langchain.lmChatOpenRouter, n8n-nodes-base.formTrigger, @n8n/n8n-nodes-langchain.chainLlm, n8n-nodes-base.set |

---

#### Manipulate PDF with Adobe developer API

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Manipulate PDF with Adobe developer API.json` |
| **Total Nodes** | 20 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Dropbox |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.switch, n8n-nodes-base.merge... |

**Tags:** `dropbox`

---

#### Remove Personally Identifiable Information (PII) from CSV Files with OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Remove Personally Identifiable Information (PII) from CSV Files with OpenAI.json` |
| **Total Nodes** | 10 |
| **Triggers** | n8n-nodes-base.googleDriveTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.extractFromFile, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.googleDrive... |

**Tags:** `ai-openai` · `google-drive`

---

#### Convert URL HTML to Markdown Format and Get Page Links

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Convert URL HTML to Markdown Format and Get Page Links.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.limit, n8n-nodes-base.noOp... |

---

#### Extract and process information directly from PDF using Claude and Gemini

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Extract and process information directly from PDF using Claude and Gemini.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.extractFromFile, n8n-nodes-base.googleDrive, n8n-nodes-base.httpRequest... |

**Tags:** `google-drive`

---

#### Ask questions about a PDF using AI

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Ask questions about a PDF using AI.json` |
| **Total Nodes** | 16 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Pinecone |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.retrieverVectorStore, @n8n/n8n-nodes-langchain.chainRetrievalQa, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.document... |

**Tags:** `ai-openai` · `db-pinecone` · `google-drive`

---

#### Chat with PDF docs using AI (quoting sources)

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Chat with PDF docs using AI (quoting sources).json` |
| **Total Nodes** | 22 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | Pinecone |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.documentDefaultDataLoader, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, @n8... |

**Tags:** `ai-openai` · `db-pinecone` · `google-drive`

---

#### Transcribing Bank Statements To Markdown Using Gemini Vision AI

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Transcribing Bank Statements To Markdown Using Gemini Vision AI.json` |
| **Total Nodes** | 20 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n... |

**Tags:** `ai-gemini` · `google-drive`

---

#### Extract data from resume and create PDF with Gotenberg

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Extract data from resume and create PDF with Gotenberg.json` |
| **Total Nodes** | 43 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-... |

**Tags:** `ai-openai` · `telegram`

---

#### Breakdown Documents into Study Notes using Templating MistralAI and Qdrant

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Breakdown Documents into Study Notes using Templating MistralAI and Qdrant.json` |
| **Total Nodes** | 42 |
| **Triggers** | n8n-nodes-base.localFileTrigger |
| **AI Services** | Mistral |
| **Databases** | Qdrant |
| **Integrations** | None |
| **Key Nodes** | @n8n/n8n-nodes-langchain.embeddingsMistralCloud, n8n-nodes-base.switch, n8n-nodes-base.merge, n8n-nodes-base.splitInBatches, @n8n/n8n-nodes-langchain.... |

**Tags:** `ai-mistral` · `db-qdrant`

---

#### Prepare CSV files with GPT-4

| Property | Details |
|----------|---------|
| **File Path** | `PDF_and_Document_Processing/Prepare CSV files with GPT-4Prepare CSV files with GPT-4.json` |
| **Total Nodes** | 11 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.moveBinaryData, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.openAi, n8n-nodes-base.writeBinaryFile... |

**Tags:** `ai-openai`

---


### Root

**Total Workflows:** 1

#### AI product Images

| Property | Details |
|----------|---------|
| **File Path** | `AI product imagines.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain... |

**Tags:** `ai-openai` · `google-drive`

---


### Slack

**Total Workflows:** 9

#### Creating a AI Slack Bot with Google Gemini

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Creating a AI Slack Bot with Google Gemini.json` |
| **Total Nodes** | 10 |
| **Triggers** | None |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langchain.lmChatGoogleGemini, n... |

**Tags:** `ai-gemini` · `slack`

---

#### IT Ops AI SlackBot Workflow - Chat with your knowledge base

| Property | Details |
|----------|---------|
| **File Path** | `Slack/IT Ops AI SlackBot Workflow - Chat with your knowledge base.json` |
| **Total Nodes** | 20 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-node... |

**Tags:** `ai-openai` · `slack`

---

#### Venafi Cloud Slack Cert Bot

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Venafi Cloud Slack Cert Bot.json` |
| **Total Nodes** | 38 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.switch, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `slack`

---

#### Enhance Security Operations with the Qualys Slack Shortcut Bot!

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Enhance Security Operations with the Qualys Slack Shortcut Bot!.json` |
| **Total Nodes** | 23 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.switch, n8n-nodes-base.webhook... |

---

#### My workflow 6

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Slack slash commands AI Chat Bot.json` |
| **Total Nodes** | 11 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.switch, n8n-nodes-base.slack, n8n-nodes-base.webhook... |

**Tags:** `ai-openai` · `slack`

---

#### Customer Support Channel and Ticketing System with Slack and Linear

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Customer Support Channel and Ticketing System with Slack and Linear.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-nodes-langchain.outputParserStructured, n8n-nodes-base.scheduleTrigger, n8n... |

**Tags:** `ai-openai` · `slack`

---

#### Sentiment Analysis Tracking on Support Issues with Linear and Slack

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Sentiment Analysis Tracking on Support Issues with Linear and Slack.json` |
| **Total Nodes** | 19 |
| **Triggers** | n8n-nodes-base.airtableTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Airtable |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-ba... |

**Tags:** `ai-openai` · `db-airtable` · `slack`

---

#### AI-Powered Information Monitoring with OpenAI, Google Sheets, Jina AI and Slack

| Property | Details |
|----------|---------|
| **File Path** | `Slack/AI-Powered Information Monitoring with OpenAI, Google Sheets, Jina AI and Slack.json` |
| **Total Nodes** | 31 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.rssFeedRead, n8n-nodes-base.scheduleTrigger, n8n-nodes-base.noOp... |

**Tags:** `ai-openai` · `db-google-sheets` · `slack`

---

#### piepdrive-test

| Property | Details |
|----------|---------|
| **File Path** | `Slack/Enrich Pipedrive_s Organization Data with OpenAI GPT-4o & Notify it in Slack.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.pipedriveTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Slack |
| **Key Nodes** | n8n-nodes-base.markdown, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.code, n8n-nodes-base.slack... |

**Tags:** `ai-openai` · `slack`

---


### Telegram

**Total Workflows:** 21

#### NeurochainAI Basic API Integration

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram AI Bot_ NeurochainAI Text & Image - NeurochainAI Basic API Integration.json` |
| **Total Nodes** | 29 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.telegramTrigger, n8n-nodes-base.switch, n8n-nodes-base.code... |

**Tags:** `telegram`

---

#### Send a random recipe once a day to Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Send a random recipe once a day to Telegram.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | None |
| **Databases** | Airtable |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.telegramTrigger, n8n-nodes-base.if, n8n-nodes-base.cron, n8n-nodes-base.httpRequest... |

**Tags:** `db-airtable` · `telegram`

---

#### 🤖 Telegram Messaging Agent for Text/Audio/Images

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/🤖 Telegram Messaging Agent for Text_Audio_Images.json` |
| **Total Nodes** | 39 |
| **Triggers** | None |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.convertToFile, n8n-nodes-base.extractFromFil... |

**Tags:** `ai-openai` · `telegram`

---

#### Angie, Personal AI Assistant with Telegram Voice and Text

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Angie, Personal AI Assistant with Telegram Voice and Text.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram, Gmail |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.googleCalendarTool, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-node... |

**Tags:** `ai-openai` · `telegram` · `gmail`

---

#### Agentic Telegram AI bot with LangChain nodes and new tools

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Agentic Telegram AI bot with with LangChain nodes and new tools.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langch... |

**Tags:** `ai-openai` · `telegram`

---

#### Telegram RAG pdf

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram chat with PDF.json` |
| **Total Nodes** | 20 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI, Groq |
| **Databases** | Pinecone |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.retrieverVectorStore, n8n-nodes-base.telegram, @n8n/n8n-nodes-langchain.chainRetrievalQa, n8n-nodes-base.stickyNote, @n8n/n8n... |

**Tags:** `ai-openai` · `ai-groq` · `db-pinecone` · `telegram`

---

#### Telegram AI Langchain bot

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram AI bot with LangChain nodes.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langch... |

**Tags:** `ai-openai` · `telegram`

---

#### Image Creation with OpenAI and Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Image Creation with OpenAI and Telegram.json` |
| **Total Nodes** | 12 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.telegramTrigger, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.aggregate... |

**Tags:** `ai-openai` · `telegram`

---

#### 🐋🤖 DeepSeek AI Agent + Telegram + LONG TERM Memory 🧠

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/🐋🤖 DeepSeek AI Agent + Telegram + LONG TERM Memory 🧠.json` |
| **Total Nodes** | 23 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.googleDocs, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWi... |

**Tags:** `ai-openai` · `telegram`

---

#### Detect toxic language in Telegram messages

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Detect toxic language in Telegram messages.json` |
| **Total Nodes** | 5 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.googlePerspective, n8n-nodes-base.telegramTrigger, n8n-nodes-base.noOp, n8n-nodes-base.if |

**Tags:** `telegram`

---

#### Chat with OpenAIs GPT via a simple Telegram Bot

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Chat with OpenAIs GPT via a simple Telegram Bot.json` |
| **Total Nodes** | 4 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.telegram, n8n-nodes-base.telegramTrigger |

**Tags:** `ai-openai` · `telegram`

---

#### Translate Telegram audio messages with AI (55 supported languages) v1

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Translate Telegram audio messages with AI (55 supported languages).json` |
| **Total Nodes** | 13 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.telegramTrigger, @n8n/n8n-nodes-langchain.op... |

**Tags:** `ai-openai` · `telegram`

---

#### Telegram AI-bot

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram AI Chatbot.json` |
| **Total Nodes** | 16 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.switch, n8n-nodes-base.telegramTrigger, n8n-nodes-base.openAi... |

**Tags:** `ai-openai` · `telegram`

---

#### AI-Powered Children_s Arabic Storytelling on Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/AI-Powered Children_s Arabic Storytelling on Telegram.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.op... |

**Tags:** `ai-openai` · `telegram`

---

#### TeleBot_KnowledgeHub

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/TeleBot_KnowledgeHub.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.formTrigger, n8n-nodes-base.telegramTrigger |
| **AI Services** | Hugging Face, Groq |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langch... |

**Tags:** `ai-hugging-face` · `ai-groq` · `telegram`

---

#### AI-Powered Children_s English Storytelling on Telegram with OpenAI

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/AI-Powered Children_s English Storytelling on Telegram with OpenAI.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.scheduleTrigger, @n8n/n8n-nodes-langchain.op... |

**Tags:** `ai-openai` · `telegram`

---

#### Telegram AI multi-format chatbot

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram AI bot assistant_ ready-made template for voice & text messages.json` |
| **Total Nodes** | 15 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWindow, @n8n/n8n-nodes-langch... |

**Tags:** `ai-openai` · `telegram`

---

#### Telegram Bot with Supabase memory and OpenAI assistant integration

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram Bot with Supabase memory and OpenAI assistant integration.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | None |
| **Databases** | Supabase |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.telegramTrigger, n8n-nodes-base.if, n8n-nodes-base.merge... |

**Tags:** `db-supabase` · `telegram`

---

#### Automated AI image analysis and response via Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Automated AI image analysis and response via Telegram.json` |
| **Total Nodes** | 8 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.telegramTrigger, n8n-nodes-base.switch, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `telegram`

---

#### Play with Spotify from Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/Telegram to Spotify with OpenAI.json` |
| **Total Nodes** | 14 |
| **Triggers** | n8n-nodes-base.telegramTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, n8n-nodes-base.spotify, n8n-nodes-base.telegramTrigger, @n8n/n8n-nodes-langchain.openAi... |

**Tags:** `ai-openai` · `telegram`

---

#### 🤖🧠 AI Agent Chatbot + LONG TERM Memory + Note Storage + Telegram

| Property | Details |
|----------|---------|
| **File Path** | `Telegram/🤖🧠 AI Agent Chatbot + LONG TERM Memory + Note Storage + Telegram.json` |
| **Total Nodes** | 21 |
| **Triggers** | @n8n/n8n-nodes-langchain.chatTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | Telegram |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.googleDocs, n8n-nodes-base.telegram, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBufferWi... |

**Tags:** `ai-openai` · `telegram`

---


### WhatsApp

**Total Workflows:** 4

#### Business WhatsApp AI RAG Chatbot

| Property | Details |
|----------|---------|
| **File Path** | `WhatsApp/Complete business WhatsApp AI-Powered RAG Chatbot using OpenAI.json` |
| **Total Nodes** | 24 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Qdrant |
| **Integrations** | WhatsApp, Google Drive |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.respondToWebhook, @n8n/n8n-nodes-langchain.vectorStoreQdrant, n8n-nodes-base.stickyNote, @n8n/n8n-nodes... |

**Tags:** `ai-openai` · `db-qdrant` · `whatsapp` · `google-drive`

---

#### Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp

| Property | Details |
|----------|---------|
| **File Path** | `WhatsApp/Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp.json` |
| **Total Nodes** | 61 |
| **Triggers** | n8n-nodes-base.executeWorkflowTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WhatsApp, Gmail |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.splitOut, n8n-nodes-base.googleCalendar, n8n-nodes-base.html, n8n-nodes-base.stickyNote... |

**Tags:** `ai-openai` · `whatsapp` · `gmail`

---

#### Respond to WhatsApp Messages with AI Like a Pro!

| Property | Details |
|----------|---------|
| **File Path** | `WhatsApp/Respond to WhatsApp Messages with AI Like a Pro!.json` |
| **Total Nodes** | 35 |
| **Triggers** | n8n-nodes-base.whatsAppTrigger |
| **AI Services** | Gemini |
| **Databases** | None |
| **Integrations** | WhatsApp |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.splitOut, n8n-nodes-base.whatsAppTrigger, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.memoryBuf... |

**Tags:** `ai-gemini` · `whatsapp`

---

#### Building Your First WhatsApp Chatbot

| Property | Details |
|----------|---------|
| **File Path** | `WhatsApp/Building Your First WhatsApp Chatbot.json` |
| **Total Nodes** | 28 |
| **Triggers** | n8n-nodes-base.manualTrigger, n8n-nodes-base.whatsAppTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WhatsApp |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.whatsAppTrigger, @n8n/n8n-nodes-langchain.toolVectorStore, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-la... |

**Tags:** `ai-openai` · `whatsapp`

---


### WordPress

**Total Workflows:** 6

#### Auto categorize wordpress template

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/Auto-Categorize blog posts in wordpress using A.I..json` |
| **Total Nodes** | 9 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WordPress |
| **Key Nodes** | @n8n/n8n-nodes-langchain.agent, n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, n8n-nodes-base.wordpre... |

**Tags:** `ai-openai` · `wordpress`

---

#### Automate Blog Creation in Brand Voice with AI

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/Automate Blog Creation in Brand Voice with AI.json` |
| **Total Nodes** | 27 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WordPress |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.html, n8n-nodes-base.stickyNote, @n8n/n8n-nodes-langchain.informationExtractor, n8n-nodes-base.manualTrigger..... |

**Tags:** `ai-openai` · `wordpress`

---

#### Auto-Tag Blog Posts in WordPress with AI

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/Auto-Tag Blog Posts in WordPress with AI.json` |
| **Total Nodes** | 32 |
| **Triggers** | n8n-nodes-base.rssFeedReadTrigger, n8n-nodes-base.executeWorkflowTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WordPress |
| **Key Nodes** | n8n-nodes-base.executeWorkflow, n8n-nodes-base.splitOut, n8n-nodes-base.filter, n8n-nodes-base.stickyNote, n8n-nodes-base.rssFeedReadTrigger... |

**Tags:** `ai-openai` · `wordpress`

---

#### RAG & GenAI App With WordPress Content

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/WordPress - AI Chatbot to enhance user experience - with Supabase and OpenAI.json` |
| **Total Nodes** | 53 |
| **Triggers** | n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.chatTrigger, n8n-nodes-base.scheduleTrigger |
| **AI Services** | OpenAI |
| **Databases** | PostgreSQL, Supabase |
| **Integrations** | WordPress |
| **Key Nodes** | @n8n/n8n-nodes-langchain.memoryPostgresChat, n8n-nodes-base.filter, n8n-nodes-base.manualTrigger, @n8n/n8n-nodes-langchain.lmChatOpenAi, @n8n/n8n-node... |

**Tags:** `ai-openai` · `db-postgresql` · `db-supabase` · `wordpress`

---

#### Write a WordPress post with AI (starting from a few keywords)

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/Write a WordPress post with AI (starting from a few keywords).json` |
| **Total Nodes** | 37 |
| **Triggers** | n8n-nodes-base.formTrigger |
| **AI Services** | OpenAI |
| **Databases** | None |
| **Integrations** | WordPress |
| **Key Nodes** | n8n-nodes-base.splitOut, n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.wordpress, n8n-nodes-base.formTrigger... |

**Tags:** `ai-openai` · `wordpress`

---

#### Automate Content Generator for WordPress with DeepSeek R1

| Property | Details |
|----------|---------|
| **File Path** | `WordPress/Automate Content Generator for WordPress with DeepSeek R1.json` |
| **Total Nodes** | 17 |
| **Triggers** | n8n-nodes-base.manualTrigger |
| **AI Services** | OpenAI |
| **Databases** | Google Sheets |
| **Integrations** | WordPress |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.manualTrigger, n8n-nodes-base.wordpress, @n8n/n8n-nodes-langchain.openAi, n8n-nodes-base.httpRequest... |

**Tags:** `ai-openai` · `db-google-sheets` · `wordpress`

---


### devops

**Total Workflows:** 2

#### Start/Stop a Docker service

| Property | Details |
|----------|---------|
| **File Path** | `devops/docker-compose-controller.json` |
| **Total Nodes** | 13 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.respondToWebhook, n8n-nodes-base.stickyNote, n8n-nodes-base.stopAndError, n8n-nodes-base.if, n8n-nodes-base.ssh... |

---

#### Update Server

| Property | Details |
|----------|---------|
| **File Path** | `devops/linux-update-via-webhook.json` |
| **Total Nodes** | 4 |
| **Triggers** | None |
| **AI Services** | None |
| **Databases** | None |
| **Integrations** | None |
| **Key Nodes** | n8n-nodes-base.stickyNote, n8n-nodes-base.respondToWebhook, n8n-nodes-base.ssh, n8n-nodes-base.webhook |

---


## Search Tags

Use these tags to quickly find workflows:

### Technology Tags

- `ai-claude`
- `ai-gemini`
- `ai-groq`
- `ai-hugging-face`
- `ai-llama`
- `ai-mistral`
- `ai-ollama`
- `ai-openai`

### Database Tags

- `db-airtable`
- `db-google-sheets`
- `db-mongodb`
- `db-mysql`
- `db-notion`
- `db-pinecone`
- `db-postgresql`
- `db-qdrant`
- `db-redis`
- `db-supabase`

### Integration Tags

- `discord`
- `dropbox`
- `email`
- `facebook`
- `github`
- `gmail`
- `google-drive`
- `jira`
- `linkedin`
- `slack`
- `telegram`
- `twitter`
- `whatsapp`
- `wordpress`

### Category Tags

- `category-ai-research-rag-and-data-analysis`
- `category-airtable`
- `category-database-and-storage`
- `category-devops`
- `category-discord`
- `category-forms-and-surveys`
- `category-gmail-and-email-automation`
- `category-google-drive-and-google-sheets`
- `category-hr-and-recruitment`
- `category-instagram-twitter-social-media`
- `category-notion`
- `category-openai-and-llms`
- `category-other-integrations-and-use-cases`
- `category-pdf-and-document-processing`
- `category-root`
- `category-slack`
- `category-telegram`
- `category-whatsapp`
- `category-wordpress`

---

*This inventory was automatically generated from workflow metadata.*