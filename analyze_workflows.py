#!/usr/bin/env python3
"""
N8N Workflow Inventory Analyzer
Scans all n8n workflow JSON files and generates comprehensive inventory and statistics
"""

import json
import os
from pathlib import Path
from collections import Counter, defaultdict
import csv
import re

# Define base directory
BASE_DIR = Path("/home/user/awesome-n8n-templates")

# Define patterns for identifying different service types
AI_SERVICES = {
    'OpenAI': ['openai', 'gpt', 'chatgpt', 'lmChatOpenAi'],
    'Claude': ['claude', 'anthropic'],
    'Gemini': ['gemini', 'palm', 'vertex', 'lmChatGoogleGemini'],
    'Mistral': ['mistral'],
    'Llama': ['llama', 'meta-llama'],
    'Cohere': ['cohere'],
    'Hugging Face': ['huggingface', 'hugging'],
    'Azure OpenAI': ['azureopenai', 'azure'],
    'Google AI': ['google.*ai', 'vertexai'],
    'NeurochainAI': ['neurochain'],
    'Groq': ['groq'],
    'Ollama': ['ollama'],
}

DATABASES = {
    'Supabase': ['supabase'],
    'Pinecone': ['pinecone'],
    'Qdrant': ['qdrant'],
    'MongoDB': ['mongodb', 'mongo'],
    'PostgreSQL': ['postgres', 'postgresql'],
    'MySQL': ['mysql'],
    'Redis': ['redis'],
    'Airtable': ['airtable'],
    'Google Sheets': ['googlesheets', 'google.*sheet'],
    'Notion': ['notion'],
    'Weaviate': ['weaviate'],
    'Chroma': ['chroma'],
}

INTEGRATIONS = {
    'Telegram': ['telegram'],
    'Slack': ['slack'],
    'Discord': ['discord'],
    'WhatsApp': ['whatsapp'],
    'Gmail': ['gmail'],
    'Email': ['email', 'imap', 'smtp'],
    'Google Drive': ['googledrive', 'google.*drive'],
    'Dropbox': ['dropbox'],
    'Twitter': ['twitter'],
    'Instagram': ['instagram'],
    'Facebook': ['facebook'],
    'LinkedIn': ['linkedin'],
    'GitHub': ['github'],
    'GitLab': ['gitlab'],
    'Jira': ['jira'],
    'Stripe': ['stripe'],
    'PayPal': ['paypal'],
    'WordPress': ['wordpress'],
}

def find_all_json_files():
    """Find all JSON workflow files in the repository"""
    json_files = []
    for root, dirs, files in os.walk(BASE_DIR):
        # Skip .git directory
        if '.git' in root:
            continue
        # Skip img directory
        if 'img' in root:
            continue
        for file in files:
            if file.endswith('.json'):
                json_files.append(Path(root) / file)
    return json_files

def get_category_from_path(file_path):
    """Extract category from file path"""
    relative_path = file_path.relative_to(BASE_DIR)
    parts = relative_path.parts
    if len(parts) > 1:
        return parts[0]
    else:
        return 'Root'

def identify_service(node_type, patterns_dict):
    """Identify services based on node type using pattern matching"""
    services = set()
    node_type_lower = node_type.lower()

    for service_name, patterns in patterns_dict.items():
        for pattern in patterns:
            if re.search(pattern, node_type_lower):
                services.add(service_name)
                break

    return services

def analyze_workflow(file_path):
    """Analyze a single workflow file and extract metadata"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Extract basic info
        workflow_name = data.get('name', file_path.stem)
        category = get_category_from_path(file_path)

        # Extract nodes
        nodes = data.get('nodes', [])
        if not nodes:
            return None

        # Collect node types
        node_types = [node.get('type', '') for node in nodes if node.get('type')]

        # Identify triggers
        triggers = [nt for nt in node_types if 'trigger' in nt.lower()]
        trigger_types = list(set(triggers))

        # Identify AI services
        ai_services = set()
        for node_type in node_types:
            ai_services.update(identify_service(node_type, AI_SERVICES))

        # Identify databases
        databases = set()
        for node_type in node_types:
            databases.update(identify_service(node_type, DATABASES))

        # Identify integrations
        integrations = set()
        for node_type in node_types:
            integrations.update(identify_service(node_type, INTEGRATIONS))

        # Count total nodes
        total_nodes = len(nodes)

        # Get unique node types
        unique_node_types = list(set(node_types))

        return {
            'file_path': str(file_path.relative_to(BASE_DIR)),
            'workflow_name': workflow_name,
            'category': category,
            'total_nodes': total_nodes,
            'node_types': unique_node_types,
            'all_node_types': node_types,  # For statistics
            'trigger_types': trigger_types,
            'ai_services': list(ai_services),
            'databases': list(databases),
            'integrations': list(integrations),
        }

    except Exception as e:
        print(f"Error analyzing {file_path}: {e}")
        return None

def generate_inventory(workflows):
    """Generate CSV inventory from workflows"""
    csv_path = BASE_DIR / 'workflow_inventory.csv'

    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            'Workflow Name',
            'Category',
            'File Path',
            'Total Nodes',
            'Triggers',
            'AI Services',
            'Databases',
            'Integrations',
            'Node Types'
        ])

        for wf in workflows:
            writer.writerow([
                wf['workflow_name'],
                wf['category'],
                wf['file_path'],
                wf['total_nodes'],
                ', '.join(wf['trigger_types']) if wf['trigger_types'] else 'None',
                ', '.join(wf['ai_services']) if wf['ai_services'] else 'None',
                ', '.join(wf['databases']) if wf['databases'] else 'None',
                ', '.join(wf['integrations']) if wf['integrations'] else 'None',
                ', '.join(wf['node_types'][:5]) + ('...' if len(wf['node_types']) > 5 else '')
            ])

    return csv_path

def calculate_statistics(workflows):
    """Calculate comprehensive statistics from workflows"""
    stats = {
        'total_workflows': len(workflows),
        'categories': Counter(),
        'node_usage': Counter(),
        'trigger_usage': Counter(),
        'ai_services': Counter(),
        'databases': Counter(),
        'integrations': Counter(),
        'workflows_by_node_count': defaultdict(int),
    }

    for wf in workflows:
        stats['categories'][wf['category']] += 1

        # Count all node types (including duplicates)
        for node_type in wf['all_node_types']:
            stats['node_usage'][node_type] += 1

        for trigger in wf['trigger_types']:
            stats['trigger_usage'][trigger] += 1

        for ai in wf['ai_services']:
            stats['ai_services'][ai] += 1

        for db in wf['databases']:
            stats['databases'][db] += 1

        for integration in wf['integrations']:
            stats['integrations'][integration] += 1

        # Group by node count
        node_count = wf['total_nodes']
        if node_count <= 5:
            stats['workflows_by_node_count']['1-5 nodes'] += 1
        elif node_count <= 10:
            stats['workflows_by_node_count']['6-10 nodes'] += 1
        elif node_count <= 20:
            stats['workflows_by_node_count']['11-20 nodes'] += 1
        else:
            stats['workflows_by_node_count']['20+ nodes'] += 1

    return stats

def print_statistics(stats):
    """Print formatted statistics"""
    print("\n" + "="*80)
    print("N8N WORKFLOW INVENTORY STATISTICS")
    print("="*80)

    print(f"\n📊 TOTAL WORKFLOWS: {stats['total_workflows']}")

    print("\n📁 WORKFLOWS BY CATEGORY:")
    for category, count in stats['categories'].most_common():
        percentage = (count / stats['total_workflows']) * 100
        print(f"  {category:45} {count:4} ({percentage:5.1f}%)")

    print("\n🔧 TOP 20 MOST USED NODES:")
    for node_type, count in stats['node_usage'].most_common(20):
        print(f"  {node_type:60} {count:4}")

    print("\n⚡ TRIGGER TYPES:")
    for trigger, count in stats['trigger_usage'].most_common():
        print(f"  {trigger:60} {count:4}")

    print("\n🤖 AI/LLM SERVICES:")
    if stats['ai_services']:
        for service, count in stats['ai_services'].most_common():
            print(f"  {service:45} {count:4}")
    else:
        print("  None detected")

    print("\n💾 DATABASES/STORAGE:")
    if stats['databases']:
        for db, count in stats['databases'].most_common():
            print(f"  {db:45} {count:4}")
    else:
        print("  None detected")

    print("\n🔌 INTEGRATIONS:")
    if stats['integrations']:
        for integration, count in stats['integrations'].most_common():
            print(f"  {integration:45} {count:4}")
    else:
        print("  None detected")

    print("\n📏 WORKFLOWS BY COMPLEXITY:")
    for size_range, count in sorted(stats['workflows_by_node_count'].items()):
        percentage = (count / stats['total_workflows']) * 100
        print(f"  {size_range:20} {count:4} ({percentage:5.1f}%)")

    print("\n" + "="*80)

def identify_patterns(workflows):
    """Identify interesting patterns in the workflows"""
    patterns = []

    # Pattern 1: Workflows using multiple AI services
    multi_ai = [wf for wf in workflows if len(wf['ai_services']) > 1]
    if multi_ai:
        patterns.append(f"Found {len(multi_ai)} workflows using multiple AI services")

    # Pattern 2: Complex RAG workflows (AI + Database + Vector)
    rag_workflows = []
    for wf in workflows:
        has_ai = len(wf['ai_services']) > 0
        has_db = len(wf['databases']) > 0
        has_vector = any('vector' in nt.lower() for nt in wf['all_node_types'])
        if has_ai and has_db and has_vector:
            rag_workflows.append(wf)
    if rag_workflows:
        patterns.append(f"Found {len(rag_workflows)} RAG (Retrieval-Augmented Generation) workflows")

    # Pattern 3: Chat/Messaging bot workflows
    chat_bots = []
    for wf in workflows:
        has_messaging = any(msg in wf['integrations'] for msg in ['Telegram', 'Slack', 'Discord', 'WhatsApp'])
        has_ai = len(wf['ai_services']) > 0
        if has_messaging and has_ai:
            chat_bots.append(wf)
    if chat_bots:
        patterns.append(f"Found {len(chat_bots)} AI-powered chat/messaging bot workflows")

    # Pattern 4: Document processing workflows
    doc_workflows = [wf for wf in workflows if wf['category'] == 'PDF_and_Document_Processing']
    if doc_workflows:
        patterns.append(f"Found {len(doc_workflows)} document processing workflows")

    # Pattern 5: Workflows without triggers (sub-workflows or manual)
    no_trigger = [wf for wf in workflows if not wf['trigger_types']]
    if no_trigger:
        patterns.append(f"Found {len(no_trigger)} workflows without triggers (likely sub-workflows or manual execution)")

    # Pattern 6: Most common AI + Integration combinations
    ai_integration_combos = Counter()
    for wf in workflows:
        if wf['ai_services'] and wf['integrations']:
            for ai in wf['ai_services']:
                for integration in wf['integrations']:
                    ai_integration_combos[(ai, integration)] += 1

    if ai_integration_combos:
        top_combo = ai_integration_combos.most_common(1)[0]
        patterns.append(f"Most common AI + Integration: {top_combo[0][0]} + {top_combo[0][1]} ({top_combo[1]} workflows)")

    return patterns

def main():
    """Main execution function"""
    print("🔍 Scanning for n8n workflow files...")
    json_files = find_all_json_files()
    print(f"Found {len(json_files)} JSON files")

    print("\n📖 Analyzing workflows...")
    workflows = []
    for i, file_path in enumerate(json_files, 1):
        if i % 50 == 0:
            print(f"  Processed {i}/{len(json_files)} files...")
        result = analyze_workflow(file_path)
        if result:
            workflows.append(result)

    print(f"\n✅ Successfully analyzed {len(workflows)} workflows")

    print("\n💾 Generating CSV inventory...")
    csv_path = generate_inventory(workflows)
    print(f"✅ Inventory saved to: {csv_path}")

    print("\n📊 Calculating statistics...")
    stats = calculate_statistics(workflows)
    print_statistics(stats)

    print("\n🔎 Identifying interesting patterns...")
    patterns = identify_patterns(workflows)
    print("\n🎯 INTERESTING PATTERNS DISCOVERED:")
    for i, pattern in enumerate(patterns, 1):
        print(f"  {i}. {pattern}")

    print("\n" + "="*80)
    print("✨ Analysis complete!")
    print(f"📄 Full inventory available at: {csv_path}")
    print("="*80 + "\n")

if __name__ == '__main__':
    main()
