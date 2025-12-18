# Scraping Ragie Documentation to Create a Self-Documenting RAG

## Concept

Use Ragie to document itself! Scrape docs.ragie.ai and upload to Ragie, then query the Ragie API documentation using the Ragie API. 🤯

## Two Approaches

### 1. Basic Scraper (`scrape_ragie_docs.py`)
- Crawls docs.ragie.ai recursively
- Follows links within the domain
- Saves as markdown files
- Uploads to Ragie partition

### 2. Advanced Scraper (`scrape_ragie_docs_advanced.py`)
- **Strategy 1**: Tries to fetch OpenAPI/Swagger spec
- **Strategy 2**: Parses sitemap.xml for all URLs
- **Strategy 3**: Falls back to manual key pages
- More comprehensive and structured

## Installation

```bash
cd /Users/zacelston/code/terramiso

# Install dependencies
pip install beautifulsoup4 requests python-dotenv

# Make scripts executable
chmod +x scrape_ragie_docs.py
chmod +x scrape_ragie_docs_advanced.py
```

## Usage

### Quick Start (Basic)

```bash
# Scrape and upload to "ragie-docs" partition
python3 scrape_ragie_docs.py

# Custom partition
python3 scrape_ragie_docs.py --partition answera

# Just scrape, don't upload
python3 scrape_ragie_docs.py --skip-upload

# Limit pages
python3 scrape_ragie_docs.py --max-pages 20
```

### Advanced Scraping

```bash
# Try all strategies
python3 scrape_ragie_docs_advanced.py

# Custom settings
python3 scrape_ragie_docs_advanced.py \
  --partition ragie-docs \
  --output-dir ./docs \
  --max-pages 50
```

## What Gets Scraped

### From docs.ragie.ai:
- API Reference
- Quickstart guides
- Retrieval documentation
- Document upload guides
- Partition management
- Authentication
- SDKs and integrations
- Best practices
- Examples and tutorials

### From OpenAPI Spec (if available):
- All API endpoints
- Request/response schemas
- Parameters and types
- Authentication methods
- Error codes

## Output

### Markdown Files
```
ragie_docs/
├── 000_API_Overview.md
├── 001_GET_documents.md
├── 002_POST_retrievals.md
├── 003_Quickstart_Guide.md
├── 004_Authentication.md
└── ...
```

### Ragie Partition
- Documents uploaded to specified partition (default: `ragie-docs`)
- Metadata includes source URL, type, endpoint, method
- Indexed and ready for retrieval

## Querying the Self-Documenting RAG

Once uploaded, you can query Ragie about Ragie!

### Via MCP (Claude Desktop)

```
"How do I use the Ragie retrieval API?"
"What parameters does the upload endpoint accept?"
"How do I filter documents by metadata?"
"What's the difference between fast and hi_res mode?"
"How do I implement pagination in Ragie?"
```

### Via Python

```python
import requests

headers = {
    'Authorization': 'Bearer YOUR_API_KEY',
    'Content-Type': 'application/json'
}

payload = {
    'query': 'How do I upload documents to Ragie?',
    'partition': 'ragie-docs',
    'topK': 5,
    'rerank': True
}

response = requests.post(
    'https://api.ragie.ai/retrievals',
    headers=headers,
    json=payload
)

chunks = response.json()['scored_chunks']
for chunk in chunks:
    print(chunk['text'])
```

## Benefits

### 1. Self-Documenting System
- Ragie documentation lives in Ragie
- Always up-to-date with latest scrape
- Semantic search across all docs

### 2. Better Developer Experience
- Ask natural language questions
- Get relevant code examples
- Find related endpoints quickly

### 3. Integration Testing
- Test Ragie's own retrieval quality
- Benchmark against documentation
- Validate metadata filtering

### 4. Offline Access
- Markdown files saved locally
- Can be version controlled
- Portable documentation

## Advanced Features

### Custom Metadata

```python
metadata = {
    'source': 'docs.ragie.ai',
    'type': 'documentation',
    'category': 'api-reference',
    'endpoint': '/documents',
    'method': 'POST',
    'version': '1.0'
}
```

### Filtering Queries

```python
# Only search API reference docs
payload = {
    'query': 'upload parameters',
    'partition': 'ragie-docs',
    'filter': {
        'category': {'$eq': 'api-reference'}
    }
}
```

### Update Strategy

```bash
# Re-scrape weekly to stay current
0 0 * * 0 cd /path/to/terramiso && python3 scrape_ragie_docs_advanced.py
```

## Troubleshooting

### No documents scraped
- Check if docs.ragie.ai is accessible
- Try the advanced scraper (multiple strategies)
- Manually specify key URLs

### Upload fails
- Verify RAGIE_API_KEY is set
- Check partition exists
- Ensure file size < limits

### Missing content
- Adjust CSS selectors in scraper
- Increase max-pages limit
- Check for JavaScript-rendered content

## Example Workflow

```bash
# 1. Scrape Ragie docs
python3 scrape_ragie_docs_advanced.py --partition ragie-docs

# 2. Update MCP server to include ragie-docs partition
# Edit mcp_ragie_server.py to add ragie-docs option

# 3. Query via Claude Desktop
# "How do I use the Ragie API to upload PDFs?"

# 4. Get instant, accurate answers from Ragie's own docs!
```

## Meta-RAG Use Cases

### 1. Customer Support
- Support agents query Ragie docs via Ragie
- Instant answers to API questions
- Consistent, accurate responses

### 2. Developer Onboarding
- New developers ask questions naturally
- Find relevant examples quickly
- Discover related features

### 3. Documentation Testing
- Verify docs are comprehensive
- Find gaps in documentation
- Test retrieval quality

### 4. API Discovery
- "What endpoints are available?"
- "How do I filter by date?"
- "What authentication methods exist?"

## Future Enhancements

### Automatic Updates
```python
# Check for doc changes daily
# Re-scrape only updated pages
# Maintain version history
```

### Multi-Source Aggregation
```python
# Combine docs.ragie.ai + GitHub issues + blog posts
# Create comprehensive knowledge base
# Cross-reference related content
```

### Interactive Examples
```python
# Extract code examples
# Make them executable
# Test against live API
```

## Summary

**Ragie documenting Ragie = Meta-RAG perfection!** 🎯

- ✅ Self-documenting system
- ✅ Natural language queries
- ✅ Always up-to-date
- ✅ Better developer experience
- ✅ Integration testing platform

**Try it now:**
```bash
python3 scrape_ragie_docs_advanced.py
```

Then ask Claude: *"How do I use the Ragie API?"* 🚀
