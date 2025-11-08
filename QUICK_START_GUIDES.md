# n8n Workflow Quick Start Guide

Welcome to the n8n workflow quick start guide! This guide will help you navigate our collection of 280+ workflows and find the perfect starting point for your automation journey.

---

## Table of Contents

1. [Top 10 Workflows for Beginners](#top-10-workflows-for-beginners)
2. [Top 10 Most Popular Workflows](#top-10-most-popular-workflows)
3. [Use Case Guides](#use-case-guides)
4. [Technology Selection Guide](#technology-selection-guide)
5. [Common Patterns Library](#common-patterns-library)

---

## Top 10 Workflows for Beginners

These workflows are simple to set up and understand, with fewer nodes and straightforward logic. Perfect for learning n8n!

### 1. **Chat with OpenAI GPT via a simple Telegram Bot** (4 nodes)
- **Location:** `Telegram/Chat with OpenAIs GPT via a simple Telegram Bot.json`
- **What it does:** Basic AI chatbot on Telegram
- **Key nodes:** Telegram Trigger, AI Agent, OpenAI Chat
- **Why start here:** Minimal setup, instant results, teaches trigger + AI agent basics

### 2. **Update Server** (4 nodes)
- **Location:** `devops/linux-update-via-webhook.json`
- **What it does:** Run server updates via webhook
- **Key nodes:** Webhook, SSH
- **Why start here:** Learn webhooks and remote command execution

### 3. **Detect toxic language in Telegram messages** (5 nodes)
- **Location:** `Telegram/Detect toxic language in Telegram messages.json`
- **What it does:** Moderate Telegram messages using Google Perspective API
- **Key nodes:** Telegram Trigger, Google Perspective, If/Switch
- **Why start here:** Understand content moderation and conditional logic

### 4. **Chat with local LLMs using n8n and Ollama** (5 nodes)
- **Location:** `OpenAI_and_LLMs/Chat with local LLMs using n8n and Ollama.json`
- **What it does:** Self-hosted AI chat using Ollama
- **Key nodes:** Chat Trigger, Ollama LLM, Chain
- **Why start here:** Learn to use local AI models (no API costs!)

### 5. **Generate audio from text using OpenAI** (5 nodes)
- **Location:** `OpenAI_and_LLMs/Generate audio from text using OpenAI and Webhook _ Text to Speech Workflow.json`
- **What it does:** Text-to-speech API
- **Key nodes:** Webhook, OpenAI TTS, Respond to Webhook
- **Why start here:** Simple webhook-based API creation

### 6. **Image to license plate number** (5 nodes)
- **Location:** `PDF_and_Document_Processing/Extract license plate number from image uploaded via an n8n form.json`
- **What it does:** Extract text from images using AI vision
- **Key nodes:** Form Trigger, OpenRouter Vision, Chain
- **Why start here:** Learn form handling and AI vision

### 7. **Add positive feedback messages to Notion** (6 nodes)
- **Location:** `Notion/Add positive feedback messages to a table in Notion.json`
- **What it does:** Filter positive feedback using sentiment analysis
- **Key nodes:** Typeform Trigger, Google NLP, Notion
- **Why start here:** Sentiment analysis + database integration

### 8. **Transform Image to Lego Style** (5 nodes)
- **Location:** `OpenAI_and_LLMs/Transform Image to Lego Style Using Line and Dall-E.json`
- **What it does:** Convert images to Lego style using AI
- **Key nodes:** Webhook, HTTP Request, DALL-E
- **Why start here:** Fun creative use case with image generation

### 9. **Query Perplexity AI from workflows** (6 nodes)
- **Location:** `AI_Research_RAG_and_Data_Analysis/Query Perplexity AI from your n8n workflows.json`
- **What it does:** Research assistant using Perplexity API
- **Key nodes:** Manual Trigger, HTTP Request
- **Why start here:** Learn HTTP request basics and API integration

### 10. **Generate Text-to-Speech Using Elevenlabs** (6 nodes)
- **Location:** `OpenAI_and_LLMs/Generate Text-to-Speech Using Elevenlabs via API.json`
- **What it does:** High-quality voice synthesis
- **Key nodes:** Webhook, HTTP Request
- **Why start here:** Alternative TTS service, API best practices

---

## Top 10 Most Popular Workflows

Complex, feature-rich workflows that showcase advanced n8n capabilities. Great for learning advanced patterns!

### 1. **API Schema Extractor** (88 nodes)
- **Location:** `Other_Integrations_and_Use_Cases/API Schema Extractor.json`
- **Category:** Advanced tooling
- **Key features:** Multi-workflow orchestration, schema analysis, AI-powered extraction
- **Technologies:** Gemini AI, Google Sheets, Qdrant, Google Drive
- **Use for:** Building comprehensive API documentation systems

### 2. **Selenium Ultimate Scraper Workflow** (63 nodes)
- **Location:** `AI_Research_RAG_and_Data_Analysis/Ultimate Scraper Workflow for n8n.json`
- **Category:** Web scraping
- **Key features:** Browser automation, AI content extraction, data processing
- **Technologies:** OpenAI, Selenium
- **Use for:** Advanced web scraping with AI-powered data extraction

### 3. **Automate Sales Meeting Prep with AI & APIFY** (61 nodes)
- **Location:** `WhatsApp/Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp.json`
- **Category:** Sales automation
- **Key features:** Meeting analysis, research automation, WhatsApp integration
- **Technologies:** OpenAI, WhatsApp, Gmail, Google Calendar
- **Use for:** Automated sales intelligence and prep

### 4. **Auto-generate documentation for n8n workflows** (60 nodes)
- **Location:** `OpenAI_and_LLMs/📚 Auto-generate documentation for n8n workflows with GPT and Docsify.json`
- **Category:** DevOps/Documentation
- **Key features:** Workflow analysis, documentation generation
- **Technologies:** OpenAI
- **Use for:** Creating automated workflow documentation

### 5. **RAG & GenAI App With WordPress Content** (53 nodes)
- **Location:** `WordPress/WordPress - AI Chatbot to enhance user experience - with Supabase and OpenAI.json`
- **Category:** Content management + RAG
- **Key features:** Vector storage, chat interface, content indexing
- **Technologies:** OpenAI, PostgreSQL, Supabase, WordPress
- **Use for:** Building AI chatbots for WordPress sites

### 6. **AI Data Extraction with Dynamic Prompts and Airtable** (51 nodes)
- **Location:** `OpenAI_and_LLMs/AI Data Extraction with Dynamic Prompts and Airtable.json`
- **Category:** Data extraction
- **Key features:** Dynamic prompt generation, structured extraction
- **Technologies:** OpenAI, Airtable
- **Use for:** Scalable data extraction workflows

### 7. **BambooHR AI-Powered Company Policies Chatbot** (50 nodes)
- **Location:** `HR_and_Recruitment/BambooHR AI-Powered Company Policies and Benefits Chatbot.json`
- **Category:** HR automation
- **Key features:** RAG, memory management, policy Q&A
- **Technologies:** OpenAI, Supabase
- **Use for:** HR knowledge base chatbots

### 8. **Send a ChatGPT email reply and save responses** (49 nodes)
- **Location:** `Gmail_and_Email_Automation/Send a ChatGPT email reply and save responses to Google Sheets.json`
- **Category:** Email automation
- **Key features:** Email analysis, AI responses, tracking
- **Technologies:** OpenAI, Google Sheets, Gmail
- **Use for:** Intelligent email automation systems

### 9. **AI Agent for Top n8n Creators Leaderboard** (49 nodes)
- **Location:** `OpenAI_and_LLMs/🤖🧑‍💻 AI Agent for Top n8n Creators Leaderboard Reporting.json`
- **Category:** Analytics & Reporting
- **Key features:** Multi-source data aggregation, AI analysis
- **Technologies:** OpenAI, Gemini, Telegram, Google Drive
- **Use for:** Building comprehensive reporting systems

### 10. **Hacker News to Video Content** (48 nodes)
- **Location:** `AI_Research_RAG_and_Data_Analysis/Hacker News to Video Content.json`
- **Category:** Content creation
- **Key features:** Content scraping, video generation, multi-platform posting
- **Technologies:** OpenAI, LinkedIn, Twitter, Google Drive
- **Use for:** Automated content creation pipelines

---

## Use Case Guides

### "I want to build a chatbot"

#### **Telegram Chatbots**
1. **Simple starter:** Chat with OpenAI GPT via Telegram (4 nodes)
   - `Telegram/Chat with OpenAIs GPT via a simple Telegram Bot.json`

2. **With memory:** Telegram AI bot with LangChain nodes (12 nodes)
   - `Telegram/Telegram AI bot with LangChain nodes.json`

3. **Voice + Text:** Angie, Personal AI Assistant (15 nodes)
   - `Telegram/Angie, Personal AI Assistant with Telegram Voice and Text.json`

4. **RAG-powered:** Telegram chat with PDF (20 nodes)
   - `Telegram/Telegram chat with PDF.json`

5. **Advanced agent:** Telegram Messaging Agent for Text/Audio/Images (39 nodes)
   - `Telegram/🤖 Telegram Messaging Agent for Text_Audio_Images.json`

#### **WhatsApp Chatbots**
1. **Simple:** Building Your First WhatsApp Chatbot (28 nodes)
   - `WhatsApp/Building Your First WhatsApp Chatbot.json`

2. **Business RAG:** Complete business WhatsApp AI-Powered RAG Chatbot (24 nodes)
   - `WhatsApp/Complete business WhatsApp AI-Powered RAG Chatbot using OpenAI.json`

3. **With Gemini:** Respond to WhatsApp Messages with AI (35 nodes)
   - `WhatsApp/Respond to WhatsApp Messages with AI Like a Pro!.json`

#### **Slack Chatbots**
1. **Simple:** Creating a AI Slack Bot with Google Gemini (10 nodes)
   - `Slack/Creating a AI Slack Bot with Google Gemini.json`

2. **IT Ops:** IT Ops AI SlackBot - Chat with knowledge base (20 nodes)
   - `Slack/IT Ops AI SlackBot Workflow - Chat with your knowledge base.json`

3. **Slash commands:** Slack slash commands AI Chat Bot (11 nodes)
   - `Slack/Slack slash commands AI Chat Bot.json`

#### **Discord Chatbots**
1. **Basic:** Discord AI-powered bot (9 nodes)
   - `Discord/Discord AI-powered bot.json`

2. **With summaries:** Share YouTube Videos with AI Summaries (8 nodes)
   - `Discord/Share YouTube Videos with AI Summaries on Discord.json`

#### **Web Chatbots**
1. **Branded website chatbot:** Create a Branded AI-Powered Website Chatbot (24 nodes)
   - `OpenAI_and_LLMs/Create a Branded AI-Powered Website Chatbot.json`

2. **WordPress chatbot:** RAG & GenAI App With WordPress Content (53 nodes)
   - `WordPress/WordPress - AI Chatbot to enhance user experience - with Supabase and OpenAI.json`

---

### "I want to automate emails"

#### **Email Classification & Labeling**
1. **Basic labeling:** Auto-label incoming Gmail messages with AI (19 nodes)
   - `Gmail_and_Email_Automation/Auto-label incoming Gmail messages with AI nodes.json`

2. **Contact form routing:** Contact Form Text Classifier for eCommerce (14 nodes)
   - `Gmail_and_Email_Automation/Modular & Customizable AI-Powered Email Routing_ Text Classifier for eCommerce.json`

3. **Outlook categorization:** Auto Categorise Outlook Emails with AI (36 nodes)
   - `Gmail_and_Email_Automation/Auto Categorise Outlook Emails with AI.json`

#### **Email Responses**
1. **Draft generation:** Gmail AI auto-responder (12 nodes)
   - `Gmail_and_Email_Automation/Gmail AI Auto-Responder_ Create Draft Replies to incoming emails.json`

2. **With approval:** AI Email processing with approval (17 nodes)
   - `Gmail_and_Email_Automation/AI-powered email processing autoresponder and response approval (Yes_No).json`

3. **Complete system:** Send a ChatGPT email reply (49 nodes)
   - `Gmail_and_Email_Automation/Send a ChatGPT email reply and save responses to Google Sheets.json`

#### **Email Analysis**
1. **Sentiment analysis:** Analyze Suspicious Email Contents with ChatGPT (25 nodes)
   - `Gmail_and_Email_Automation/Analyze & Sort Suspicious Email Contents with ChatGPT.json`

2. **Email summarization:** Email Summary Agent (9 nodes)
   - `Gmail_and_Email_Automation/Email Summary Agent.json`

3. **Spending tracker:** Extract spending history from Gmail (24 nodes)
   - `Gmail_and_Email_Automation/Extract spending history from gmail to google sheet.json`

#### **Email Integration**
1. **lemlist automation:** Classify lemlist replies using OpenAI (18 nodes)
   - `Gmail_and_Email_Automation/Classify lemlist replies using OpenAI and automate reply handling.json`

2. **Outlook assistant:** Microsoft Outlook AI Email Assistant (28 nodes)
   - `Gmail_and_Email_Automation/Microsoft Outlook AI Email Assistant with contact support from Monday and Airtable.json`

---

### "I want to process documents"

#### **PDF Processing**
1. **Simple extraction:** Ask questions about a PDF using AI (16 nodes)
   - `PDF_and_Document_Processing/Ask questions about a PDF using AI.json`

2. **Chat with sources:** Chat with PDF docs using AI (quoting sources) (22 nodes)
   - `PDF_and_Document_Processing/Chat with PDF docs using AI (quoting sources).json`

3. **Gemini Vision:** Extract text from PDF using Vertex AI (16 nodes)
   - `PDF_and_Document_Processing/Extract text from PDF and image using Vertex AI (Gemini) into CSV.json`

4. **Resume parsing:** CV Resume PDF Parsing with Multimodal Vision AI (13 nodes)
   - `PDF_and_Document_Processing/CV Resume PDF Parsing with Multimodal Vision AI.json`

5. **Invoice extraction:** Invoice data extraction with LlamaParse and OpenAI (26 nodes)
   - `PDF_and_Document_Processing/Invoice data extraction with LlamaParse and OpenAI.json`

#### **Audio/Video Processing**
1. **Transcription:** Transcribe Audio Files, Summarize with GPT-4 (8 nodes)
   - `PDF_and_Document_Processing/Transcribe Audio Files, Summarize with GPT-4, and Store in Notion.json`

2. **Translation:** Translate audio using AI (12 nodes)
   - `OpenAI_and_LLMs/Translate audio using AI.json`

3. **YouTube summaries:** Summarize YouTube Videos from Transcript (10 nodes)
   - `OpenAI_and_LLMs/Summarize YouTube Videos from Transcript.json`

#### **Image Processing**
1. **Vision analysis:** Automate Image Validation Tasks using AI Vision (11 nodes)
   - `OpenAI_and_LLMs/Automate Image Validation Tasks using AI Vision.json`

2. **License plate extraction:** Image to license plate number (5 nodes)
   - `PDF_and_Document_Processing/Extract license plate number from image uploaded via an n8n form.json`

3. **Image captioning:** Easy Image Captioning with Gemini 1.5 Pro (16 nodes)
   - `OpenAI_and_LLMs/Easy Image Captioning with Gemini 1.5 Pro.json`

4. **Background removal:** Remove Background from Google Drive Images (16 nodes)
   - `Google_Drive_and_Google_Sheets/Automatic Background Removal for Images in Google Drive.json`

#### **Data Extraction**
1. **PII removal:** Remove PII from CSV Files with OpenAI (10 nodes)
   - `PDF_and_Document_Processing/Remove Personally Identifiable Information (PII) from CSV Files with OpenAI.json`

2. **HTML to Markdown:** Convert URL HTML to Markdown (17 nodes)
   - `PDF_and_Document_Processing/Convert URL HTML to Markdown Format and Get Page Links.json`

3. **CSV preparation:** Prepare CSV files with GPT-4 (11 nodes)
   - `PDF_and_Document_Processing/Prepare CSV files with GPT-4Prepare CSV files with GPT-4.json`

---

### "I want to use RAG"

#### **RAG Basics**
1. **Simple starter:** Ask questions about a PDF using AI (16 nodes)
   - `PDF_and_Document_Processing/Ask questions about a PDF using AI.json`
   - **Vector DB:** Pinecone
   - **AI Service:** OpenAI

2. **Chat with sources:** Chat with PDF docs (quoting sources) (22 nodes)
   - `PDF_and_Document_Processing/Chat with PDF docs using AI (quoting sources).json`
   - **Vector DB:** Pinecone
   - **AI Service:** OpenAI

#### **RAG with Different Vector Databases**

**Pinecone:**
- **Google Drive RAG:** RAG Chatbot for Company Documents (18 nodes)
  - `Google_Drive_and_Google_Sheets/RAG Chatbot for Company Documents using Google Drive and Gemini.json`
  - **AI Service:** Gemini

**Qdrant:**
- **Voice chatbot:** Voice RAG Chatbot with ElevenLabs (23 nodes)
  - `OpenAI_and_LLMs/AI Voice Chatbot with ElevenLabs & OpenAI for Customer Service and Restaurants.json`
  - **AI Service:** OpenAI

- **Movie recommendations:** Building RAG Chatbot for Movie Recommendations (27 nodes)
  - `AI_Research_RAG_and_Data_Analysis/Building RAG Chatbot for Movie Recommendations with Qdrant and Open AI.json`
  - **AI Service:** OpenAI

- **Mistral RAG:** Build a Financial Documents Assistant (29 nodes)
  - `AI_Research_RAG_and_Data_Analysis/Build a Financial Documents Assistant using Qdrant and Mistral.ai.json`
  - **AI Service:** Mistral

**Supabase:**
- **Notion RAG:** Upsert documents in vector store (34 nodes)
  - `Notion/Upsert huge documents in a vector store with Supabase and Notion.json`
  - **AI Service:** OpenAI

- **File chat:** AI Agent To Chat With Files In Supabase Storage (33 nodes)
  - `OpenAI_and_LLMs/AI Agent To Chat With Files In Supabase Storage.json`
  - **AI Service:** OpenAI

#### **Advanced RAG Patterns**
1. **Context-Aware Chunking:** RAG with Context-Aware Chunking (17 nodes)
   - `Google_Drive_and_Google_Sheets/RAG_Context-Aware Chunking _ Google Drive to Pinecone via OpenRouter & Gemini.json`

2. **WooCommerce Personal Shopper:** OpenAI Personal Shopper with RAG (25 nodes)
   - `OpenAI_and_LLMs/Personal Shopper Chatbot for WooCommerce with RAG using Google Drive and openAI.json`

3. **WordPress Knowledge Base:** WordPress AI Chatbot (53 nodes)
   - `WordPress/WordPress - AI Chatbot to enhance user experience - with Supabase and OpenAI.json`

4. **Email RAG:** Email Auto-responder with RAG (26 nodes)
   - `OpenAI_and_LLMs/AI-Powered Email Automation for Business_ Summarize & Respond with RAG.json`

---

### "I want to integrate with databases"

#### **PostgreSQL**
1. **Chat with DB:** Chat with PostgreSQL Database (11 nodes)
   - `Database_and_Storage/Chat with Postgresql Database.json`
   - **Use case:** Natural language database queries
   - **AI Service:** OpenAI

2. **With memory:** AI Agent to chat with PostgreSQL (11 nodes)
   - `OpenAI_and_LLMs/AI Agent to chat with Supabase_PostgreSQL DB.json`
   - **Use case:** Conversational database interface
   - **AI Service:** OpenAI

3. **PostgreSQL memory:** Memory with PostgreSQL (Multiple workflows)
   - **Use case:** Long-term conversation memory storage

#### **Google Sheets**
1. **Chat with sheets:** Chat with a Google Sheet using AI (19 nodes)
   - `Google_Drive_and_Google_Sheets/Chat with a Google Sheet using AI.json`
   - **Use case:** Natural language spreadsheet queries
   - **AI Service:** OpenAI

2. **Lead qualification:** Qualify new leads in Google Sheets (9 nodes)
   - `Google_Drive_and_Google_Sheets/Qualify new leads in Google Sheets via OpenAI_s GPT-4.json`
   - **Use case:** Automated lead scoring
   - **AI Service:** OpenAI

3. **Expense tracker:** Simple Expense Tracker (10 nodes)
   - `Google_Drive_and_Google_Sheets/Simple Expense Tracker with n8n Chat, AI Agent and Google Sheets.json`
   - **Use case:** Personal finance automation
   - **AI Service:** OpenAI

4. **Form feedback:** Summarize Google Sheets form feedback (10 nodes)
   - `Google_Drive_and_Google_Sheets/Summarize Google Sheets form feedback via OpenAI_s GPT-4.json`
   - **Use case:** Feedback analysis
   - **AI Service:** OpenAI

#### **Airtable**
1. **AI agent:** AI Agent to chat with Airtable (41 nodes)
   - `Airtable/AI Agent to chat with Airtable and analyze data.json`
   - **Use case:** Data analysis and querying
   - **AI Service:** OpenAI

2. **Social media:** AI Social Media Caption Creator (10 nodes)
   - `OpenAI_and_LLMs/AI Social Media Caption Creator creates social media post captions in Airtable.json`
   - **Use case:** Content creation
   - **AI Service:** OpenAI

3. **Obsidian integration:** Get Airtable data via AI (7 nodes)
   - `Airtable/Get Airtable data via AI and Obsidian Notes.json`
   - **Use case:** Knowledge management
   - **AI Service:** OpenAI

#### **MongoDB**
1. **Movie recommendations:** MongoDB AI Agent (8 nodes)
   - `Database_and_Storage/MongoDB AI Agent - Intelligent Movie Recommendations.json`
   - **Use case:** NoSQL database queries
   - **AI Service:** OpenAI

#### **MySQL**
1. **SQL query generation:** Generate SQL queries from schema (29 nodes)
   - `Database_and_Storage/Generate SQL queries from schema only - AI-powered.json`
   - **Use case:** Database schema exploration
   - **AI Service:** OpenAI

#### **Notion**
1. **Knowledge base:** Notion knowledge base AI assistant (12 nodes)
   - `Notion/Notion knowledge base AI assistant.json`
   - **Use case:** Company wiki chatbot
   - **AI Service:** OpenAI

2. **Vector storage:** Store Notion Pages as Vector Documents (9 nodes)
   - `Notion/Store Notion_s Pages as Vector Documents into Supabase with OpenAI.json`
   - **Use case:** RAG on Notion content
   - **AI Service:** OpenAI

3. **LinkedIn automation:** Automate LinkedIn Posts with AI (11 nodes)
   - `Notion/Automate LinkedIn Outreach with Notion and OpenAI.json`
   - **Use case:** Content calendar automation
   - **AI Service:** OpenAI

#### **Supabase**
1. **Vector operations:** Supabase Insertion & Retrieval (21 nodes)
   - `Database_and_Storage/Supabase Insertion & Upsertion & Retrieval.json`
   - **Use case:** Vector database operations
   - **AI Service:** OpenAI

---

## Technology Selection Guide

### When to use which AI Service

#### **OpenAI** (Most Popular - 150+ workflows)
**Best for:**
- General purpose chatbots
- Text generation and completion
- Image generation (DALL-E)
- Text-to-speech and speech-to-text
- Function calling and structured outputs

**Pros:**
- Highest quality responses
- Best function calling support
- Extensive documentation
- Strong vision capabilities (GPT-4V)

**Cons:**
- More expensive than alternatives
- Requires API key and billing

**Popular workflows:**
- Telegram chatbots
- Email automation
- RAG applications
- Data extraction

#### **Gemini** (Google AI - 30+ workflows)
**Best for:**
- Vision tasks (image analysis, OCR)
- Multimodal applications
- Long context windows
- PDF processing with vision

**Pros:**
- Excellent vision capabilities
- Free tier available
- Long context support
- Good for document processing

**Cons:**
- Newer, less established
- Fewer community examples

**Popular workflows:**
- PDF/document extraction
- Image captioning
- Meeting summarization
- Vision-based web scraping

#### **Claude** (Anthropic - 10+ workflows)
**Best for:**
- Long-form content generation
- Code generation
- Research and analysis
- Complex reasoning

**Pros:**
- Strong at following instructions
- Excellent for long contexts
- Good at structured outputs
- Safe and aligned

**Cons:**
- API availability varies by region
- Pricing similar to OpenAI

**Popular workflows:**
- SEO keyword generation
- Spotify playlist classification
- Notion assistant generation

#### **Ollama** (Local/Self-hosted - 15+ workflows)
**Best for:**
- Privacy-sensitive applications
- Cost optimization (no API fees)
- Offline use cases
- Experimentation and learning

**Pros:**
- Free (self-hosted)
- Complete privacy
- No API limits
- Many model choices

**Cons:**
- Requires local setup
- Lower quality than cloud models
- Hardware requirements
- Slower inference

**Popular workflows:**
- Private chatbots
- Local data analysis
- Email categorization (self-hosted)
- Hallucination detection

#### **Mistral** (15+ workflows)
**Best for:**
- European data residency
- Cost-effective alternatives
- Document processing
- Embeddings

**Pros:**
- Good price/performance
- EU-based option
- Strong embeddings

**Cons:**
- Smaller ecosystem
- Fewer features than OpenAI

**Popular workflows:**
- Financial document assistants
- Study notes generation
- File organization

#### **Groq** (Fast inference - 10+ workflows)
**Best for:**
- Real-time applications
- High-throughput needs
- Cost-effective chat

**Pros:**
- Extremely fast
- Cost-effective
- Compatible with OpenAI API

**Cons:**
- Limited model selection
- Newer service

**Popular workflows:**
- Conversational interviews
- Real-time chat applications
- Knowledge base chatbots

---

### When to use which Vector Database

#### **Pinecone** (40+ workflows)
**Best for:**
- Production RAG applications
- Serverless deployment
- Minimal setup needed

**Pros:**
- Fully managed
- Easy to use
- Reliable performance
- Good documentation

**Cons:**
- Costs can add up
- Less control over infrastructure

**Use cases:**
- PDF chat applications
- Company knowledge bases
- Product search

#### **Qdrant** (30+ workflows)
**Best for:**
- Self-hosted solutions
- Advanced filtering
- High-performance needs

**Pros:**
- Can self-host (free)
- Advanced filtering
- Good performance
- Open source option

**Cons:**
- More setup required
- Learning curve

**Use cases:**
- Customer insights
- Survey analysis
- Voice RAG chatbots
- Tax/financial assistants

#### **Supabase** (15+ workflows)
**Best for:**
- PostgreSQL users
- All-in-one backend
- Real-time features

**Pros:**
- Combines database + vectors
- Free tier
- Real-time subscriptions
- PostgreSQL compatibility

**Cons:**
- Newer vector support
- Less specialized than dedicated vector DBs

**Use cases:**
- Notion content indexing
- File storage + search
- Apps needing DB + vectors

#### **Redis** (5+ workflows)
**Best for:**
- Low-latency needs
- Existing Redis users
- Caching + vectors

**Pros:**
- Very fast
- Multiple data structures
- Can use existing Redis

**Cons:**
- Memory-based (expensive at scale)
- Less specialized for vectors

**Use cases:**
- Message buffering
- Conversational interviews
- Session management

---

### When to use which Integration

#### **Google Sheets**
**Best for:** Simple data storage, tracking, reporting
**Complexity:** Beginner
**Use cases:** Lead tracking, expense tracking, analytics, content calendars

#### **Airtable**
**Best for:** Structured databases with UI, collaboration
**Complexity:** Intermediate
**Use cases:** CRM, content management, project tracking, job applications

#### **Notion**
**Best for:** Knowledge bases, documentation, team wikis
**Complexity:** Intermediate
**Use cases:** Company policies, documentation, task management, content planning

#### **PostgreSQL/Supabase**
**Best for:** Relational data, production apps, complex queries
**Complexity:** Advanced
**Use cases:** User management, transactional data, analytics, vector search

#### **Google Drive**
**Best for:** File storage, document sharing, PDFs
**Complexity:** Beginner
**Use cases:** Document processing, file triggers, RAG sources

---

## Common Patterns Library

### Pattern 1: Basic AI Chatbot

**Structure:**
```
Trigger (Telegram/Slack/Discord/WhatsApp)
  → AI Agent Node
    → LLM Chat (OpenAI/Gemini/etc)
    → Memory (Buffer Window)
  → Response
```

**When to use:**
- Simple Q&A bots
- Customer support
- Personal assistants

**Example workflows:**
- Chat with OpenAI GPT via Telegram (4 nodes)
- Creating a AI Slack Bot with Gemini (10 nodes)

---

### Pattern 2: RAG (Retrieval Augmented Generation)

**Structure:**
```
Document Trigger/Manual Upload
  → Document Loader
  → Text Splitter
  → Embeddings
  → Vector Store (Insert)

Chat Trigger
  → Vector Store (Retrieve)
  → AI Agent
    → Vector Store Tool
    → LLM
  → Response
```

**When to use:**
- Chat with documents
- Knowledge base Q&A
- Company policy bots
- Product support

**Key components:**
- Document loaders (PDF, CSV, text)
- Text splitters (character, token, recursive)
- Vector databases (Pinecone, Qdrant, Supabase)
- Retrieval chains

**Example workflows:**
- Ask questions about a PDF (16 nodes)
- RAG Chatbot for Company Documents (18 nodes)
- Building RAG Chatbot for Movie Recommendations (27 nodes)

---

### Pattern 3: Email Automation

**Structure:**
```
Email Trigger (Gmail/Outlook)
  → AI Classification
    → Text Classifier / LLM
  → Switch/Router
    → Route A: Auto-respond
    → Route B: Create draft
    → Route C: Forward to team
  → Action (Send/Update/Store)
```

**When to use:**
- Email triage
- Auto-responders
- Customer support
- Lead qualification

**Example workflows:**
- Auto-label incoming Gmail messages (19 nodes)
- Gmail AI auto-responder (12 nodes)
- Email Summary Agent (9 nodes)

---

### Pattern 4: Document Processing Pipeline

**Structure:**
```
File Trigger (Drive/Local/Email)
  → Extract from File
  → AI Processing
    → Vision (images/PDFs)
    → Text extraction
    → Data structuring
  → Output Parser (Structured)
  → Store (Sheets/Database/Drive)
```

**When to use:**
- Invoice processing
- Resume screening
- Document classification
- Data extraction

**Example workflows:**
- Invoice data extraction (26 nodes)
- CV Resume PDF Parsing (13 nodes)
- Extract text from PDF using Gemini (16 nodes)

---

### Pattern 5: Scheduled Content Creation

**Structure:**
```
Schedule Trigger (Cron/Interval)
  → Content Source
    → API/RSS/Database
  → AI Processing
    → Summarization
    → Image generation
    → Caption creation
  → Post to Platform(s)
    → Social media
    → Blog
    → Email
```

**When to use:**
- Social media automation
- Newsletter generation
- Blog posting
- Content syndication

**Example workflows:**
- Twitter Virtual AI Influencer (12 nodes)
- Generate Instagram Content from Trends (44 nodes)
- Daily Podcast Summary (21 nodes)

---

### Pattern 6: AI Agent with Tools

**Structure:**
```
Chat Trigger
  → AI Agent
    → LLM
    → Memory
    → Tools:
      - Calculator
      - Search (SerpAPI/Wikipedia)
      - HTTP Request
      - Database queries
      - Calendar
      - Email
  → Response
```

**When to use:**
- Multi-capability assistants
- Research agents
- Task automation
- Complex workflows

**Key features:**
- Function calling
- Tool selection
- Chain of thought
- Memory management

**Example workflows:**
- Angie, Personal AI Assistant (15 nodes)
- AI Agent: Google calendar assistant (13 nodes)
- AI web researcher for sales (22 nodes)

---

### Pattern 7: Form to AI Processing

**Structure:**
```
Form Trigger (n8n Form)
  → AI Processing
    → Structured extraction
    → Classification
    → Validation
  → Storage (Database/Sheets)
  → Notifications (Email/Slack)
  → Response to User
```

**When to use:**
- Job applications
- Lead qualification
- Survey processing
- Customer feedback

**Example workflows:**
- Conversational Interviews with AI Agents (40 nodes)
- Handling Job Application Submissions (23 nodes)
- Qualifying Appointment Requests (25 nodes)

---

### Pattern 8: Data Enrichment

**Structure:**
```
Trigger (New row/file/email)
  → Extract data
  → AI Enrichment
    → Classification
    → Sentiment analysis
    → Data extraction
    → Translation
  → Update source
  → Notify stakeholders
```

**When to use:**
- CRM enrichment
- Lead scoring
- Content categorization
- Data cleaning

**Example workflows:**
- Qualify new leads in Google Sheets (9 nodes)
- AI Social Media Caption Creator (10 nodes)
- Auto-Tag Blog Posts in WordPress (32 nodes)

---

### Pattern 9: Multi-Step Research

**Structure:**
```
Manual/Schedule Trigger
  → Research Agent
    → Web search
    → Scraping
    → Data collection
  → AI Analysis
    → Summarization
    → Insights extraction
  → Report Generation
  → Distribution (Email/Slack/Storage)
```

**When to use:**
- Market research
- Competitive analysis
- Content curation
- News aggregation

**Example workflows:**
- Open Deep Research (17 nodes)
- AI web researcher for sales (22 nodes)
- Scrape and summarize webpages (15 nodes)

---

### Pattern 10: Vision AI Processing

**Structure:**
```
Image Trigger/Upload
  → Edit Image (resize/format)
  → Vision LLM
    → Image analysis
    → OCR
    → Object detection
  → Structured Output
  → Action (Store/Respond/Process)
```

**When to use:**
- Image classification
- OCR/document scanning
- Visual inspection
- License plate reading

**Example workflows:**
- Image to license plate number (5 nodes)
- CV Resume PDF Parsing with Vision AI (13 nodes)
- Easy Image Captioning with Gemini (16 nodes)

---

### Pattern 11: Human-in-the-Loop

**Structure:**
```
Trigger
  → AI Processing
  → Wait for Approval
    → Send to Slack/Email
    → Wait for webhook response
  → Switch on approval
    → Approved: Execute
    → Rejected: Cancel/Log
```

**When to use:**
- Sensitive operations
- Email responses
- Content publishing
- Financial transactions

**Example workflows:**
- AI Email processing with approval (17 nodes)
- Ask a human when AI doesn't know (17 nodes)

---

### Pattern 12: Multi-Workflow Orchestration

**Structure:**
```
Main Workflow
  → Execute Workflow (Sub-workflow 1)
  → Execute Workflow (Sub-workflow 2)
  → Merge results
  → Process combined data
```

**When to use:**
- Complex systems
- Reusable components
- Parallel processing
- Modular architecture

**Example workflows:**
- API Schema Extractor (88 nodes)
- AI Agent for n8n Creators Leaderboard (49 nodes)

---

## Quick Reference Tables

### Workflow Complexity Guide

| Node Count | Complexity | Time to Setup | Recommended For |
|------------|-----------|---------------|-----------------|
| 4-8 nodes | Beginner | 15-30 min | Learning basics, simple automations |
| 9-15 nodes | Intermediate | 30-60 min | Standard use cases, chatbots |
| 16-25 nodes | Advanced | 1-2 hours | RAG, complex integrations |
| 26-40 nodes | Expert | 2-4 hours | Multi-step workflows, orchestration |
| 40+ nodes | Complex System | 4+ hours | Production systems, comprehensive solutions |

---

### AI Service Comparison

| Service | Cost | Quality | Speed | Best For |
|---------|------|---------|-------|----------|
| OpenAI | $$$ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | General purpose, production |
| Gemini | $$ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Vision, documents |
| Claude | $$$ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Long context, writing |
| Groq | $ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Fast inference |
| Mistral | $$ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | EU compliance, embeddings |
| Ollama | Free* | ⭐⭐⭐ | ⭐⭐ | Privacy, learning |

*Requires self-hosting

---

### Vector Database Comparison

| Database | Hosting | Cost | Setup Difficulty | Best For |
|----------|---------|------|------------------|----------|
| Pinecone | Managed | $$$ | Easy | Production, serverless |
| Qdrant | Both | Free-$$ | Medium | Self-hosted, advanced |
| Supabase | Managed | Free-$$ | Easy | PostgreSQL users |
| Redis | Both | $$ | Medium | Speed, caching |

---

## Getting Started Checklist

### For Complete Beginners:

- [ ] Start with a 4-6 node workflow
- [ ] Choose Telegram or Slack chatbot (easy to test)
- [ ] Use OpenAI (most documented)
- [ ] Test with manual triggers first
- [ ] Add memory once basic chat works
- [ ] Explore sticky notes for documentation

**Recommended first workflow:**
Chat with OpenAI GPT via a simple Telegram Bot (4 nodes)

---

### For Intermediate Users:

- [ ] Try a RAG workflow (16-20 nodes)
- [ ] Experiment with different AI services
- [ ] Add a vector database
- [ ] Implement error handling
- [ ] Use sub-workflows for modularity

**Recommended workflow:**
Ask questions about a PDF using AI (16 nodes)

---

### For Advanced Users:

- [ ] Build multi-workflow systems
- [ ] Implement human-in-the-loop
- [ ] Use multiple AI services
- [ ] Add monitoring and logging
- [ ] Optimize for cost and performance

**Recommended workflow:**
RAG & GenAI App With WordPress Content (53 nodes)

---

## Learning Path

### Week 1: Foundations
1. **Day 1-2:** Set up n8n, create first workflow (Manual Trigger → OpenAI → Response)
2. **Day 3-4:** Build simple Telegram chatbot
3. **Day 5-7:** Add memory to chatbot, explore different triggers

### Week 2: Integration
1. **Day 8-10:** Connect to Google Sheets or Airtable
2. **Day 11-12:** Email automation basics
3. **Day 13-14:** Document processing (PDF/CSV)

### Week 3: AI Patterns
1. **Day 15-17:** Build first RAG application
2. **Day 18-19:** AI agents with tools
3. **Day 20-21:** Structured outputs and data extraction

### Week 4: Production
1. **Day 22-24:** Error handling and monitoring
2. **Day 25-26:** Sub-workflows and modularity
3. **Day 27-28:** Optimization and deployment

---

## Common Pitfalls and Solutions

### Pitfall 1: Token Limits
**Problem:** AI responses get cut off or fail
**Solution:**
- Use chunking for large documents
- Implement summarization in steps
- Choose models with larger context windows (Gemini, Claude)

**Example:** See "Breakdown Documents into Study Notes" (42 nodes)

---

### Pitfall 2: Cost Overruns
**Problem:** API costs spiral unexpectedly
**Solution:**
- Set up usage monitoring
- Use cheaper models for testing (Groq, Ollama)
- Implement caching
- Batch processing where possible

**Example:** Use Ollama for development, OpenAI for production

---

### Pitfall 3: Memory Issues
**Problem:** Chatbot forgets context or gets confused
**Solution:**
- Use appropriate memory types (Buffer Window for chat, PostgreSQL for long-term)
- Limit memory size
- Implement memory clearing logic

**Example:** See "Telegram Bot with Supabase memory" (17 nodes)

---

### Pitfall 4: Rate Limits
**Problem:** API calls fail due to rate limiting
**Solution:**
- Add delay/wait nodes
- Implement batch processing
- Use multiple API keys
- Split into batches

**Example:** See workflows with "splitInBatches" node

---

### Pitfall 5: Poor Prompts
**Problem:** AI gives inconsistent or incorrect responses
**Solution:**
- Use system prompts
- Add examples (few-shot learning)
- Use structured outputs
- Test with multiple inputs

**Example:** See "Force AI to use specific output format" (11 nodes)

---

## Next Steps

1. **Browse the workflow inventory:** `/home/user/awesome-n8n-templates/workflow_inventory.csv`
2. **Pick a category** that matches your use case
3. **Start simple:** Choose a low node count workflow
4. **Iterate:** Add features incrementally
5. **Share:** Contribute improvements back to the community

---

## Resources

### Documentation
- n8n Documentation: https://docs.n8n.io
- LangChain Documentation: https://docs.langchain.com
- OpenAI API Reference: https://platform.openai.com/docs

### Community
- n8n Community Forum: https://community.n8n.io
- Discord Server: https://discord.gg/n8n
- GitHub Repository: https://github.com/n8n-io/n8n

### Learning
- n8n YouTube Channel
- Community Templates
- This repository's workflows

---

## Conclusion

This collection of 280+ workflows represents thousands of hours of community development. Whether you're building your first chatbot or architecting a complex AI system, there's a workflow here that can help.

**Remember:**
- Start simple
- Test incrementally
- Use the patterns library
- Learn from examples
- Contribute back

Happy automating! 🚀

---

*Last updated: 2025-11-08*
*Total workflows analyzed: 280*
*Categories covered: 20+*
