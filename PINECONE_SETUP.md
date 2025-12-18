# Ragie Docs → Pinecone Setup

## Why Pinecone?

- ✅ No upload limits (unlike Ragie's 402 errors)
- ✅ Free tier available
- ✅ Fast vector search
- ✅ Simple API
- ✅ Good for self-hosted RAG

## Setup Steps

### 1. Create Pinecone Account

1. Go to https://www.pinecone.io/
2. Sign up for free account
3. Create a new index:
   - **Name**: `ragie-docs`
   - **Dimensions**: `1536` (for OpenAI text-embedding-3-small)
   - **Metric**: `cosine`
   - **Cloud**: `AWS` (or your preference)
   - **Region**: `us-east-1` (or your preference)

### 2. Get API Keys

#### Pinecone API Key
1. Go to Pinecone dashboard → API Keys
2. Copy your API key
3. Copy your index host URL (format: `https://ragie-docs-xxxxx.svc.us-east-1.pinecone.io`)

#### OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy the key

### 3. Configure Environment

Add to `/Users/zacelston/code/terramiso/.env`:

```bash
# Pinecone Configuration
PINECONE_API_KEY=your-pinecone-api-key-here
PINECONE_INDEX=ragie-docs
PINECONE_INDEX_HOST=https://ragie-docs-xxxxx.svc.us-east-1.pinecone.io
PINECONE_ENVIRONMENT=us-east-1

# OpenAI for Embeddings
OPENAI_API_KEY=your-openai-api-key-here
```

### 4. Install Dependencies

```bash
cd /Users/zacelston/code/terramiso
/Users/zacelston/code/terramiso/.venv/bin/python -m pip install pinecone-client openai
```

### 5. Run the Scraper

```bash
# Scrape and upload
/Users/zacelston/code/terramiso/.venv/bin/python scrape_to_pinecone.py

# Just scrape, don't upload
/Users/zacelston/code/terramiso/.venv/bin/python scrape_to_pinecone.py --skip-upload
```

## What Gets Scraped

### From OpenAPI Spec (~47 endpoints)
- POST /documents
- GET /documents
- POST /retrievals
- GET /partitions
- All other Ragie API endpoints
- Request/response schemas
- Parameters and types

### From docs.ragie.ai (~6 pages)
- Quickstart guide
- API Reference
- Retrievals documentation
- Documents guide
- Partitions guide
- Home page

**Total**: ~53 documents

## Querying Pinecone

### Example Query Script

```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def query_ragie_docs(question):
    """Query Ragie documentation in Pinecone"""
    
    # 1. Generate embedding for question
    openai_response = requests.post(
        "https://api.openai.com/v1/embeddings",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
            "Content-Type": "application/json"
        },
        json={
            "input": question,
            "model": "text-embedding-3-small"
        }
    )
    
    embedding = openai_response.json()['data'][0]['embedding']
    
    # 2. Query Pinecone
    pinecone_response = requests.post(
        f"{os.getenv('PINECONE_INDEX_HOST')}/query",
        headers={
            "Api-Key": os.getenv('PINECONE_API_KEY'),
            "Content-Type": "application/json"
        },
        json={
            "vector": embedding,
            "topK": 5,
            "includeMetadata": True
        }
    )
    
    results = pinecone_response.json()
    
    # 3. Display results
    print(f"\nQuestion: {question}\n")
    print("="*60)
    
    for i, match in enumerate(results.get('matches', []), 1):
        print(f"\n[{i}] {match['metadata']['title']}")
        print(f"Score: {match['score']:.4f}")
        print(f"Type: {match['metadata']['type']}")
        print(f"\nContent:\n{match['metadata']['content'][:300]}...")
        print("-"*60)

# Example queries
query_ragie_docs("How do I upload a document to Ragie?")
query_ragie_docs("What parameters does the retrieval API accept?")
query_ragie_docs("How do I create a partition?")
```

## Cost Estimate

### OpenAI Embeddings
- **Model**: text-embedding-3-small
- **Cost**: $0.02 per 1M tokens
- **~53 docs** × ~500 tokens avg = ~26,500 tokens
- **Total**: ~$0.0005 (less than a penny!)

### Pinecone
- **Free tier**: 1 index, 100K vectors
- **Our usage**: ~53 vectors
- **Cost**: FREE ✅

## Advantages Over Ragie

1. **No Upload Limits**: Pinecone free tier allows 100K vectors
2. **No 402 Errors**: No payment required for basic usage
3. **Full Control**: You own the data and infrastructure
4. **Flexible Metadata**: Store whatever you want
5. **Fast Queries**: Optimized vector search
6. **Multiple Indexes**: Can create separate indexes for different docs

## Integration with MCP

You can create a Pinecone MCP server similar to the Ragie one:

```python
# mcp_pinecone_server.py
# Similar structure to mcp_ragie_server.py
# But queries Pinecone instead of Ragie
```

## Next Steps

1. ✅ Set up Pinecone account
2. ✅ Get API keys
3. ✅ Configure .env
4. ✅ Run scraper
5. ✅ Test queries
6. 🔄 Create Pinecone MCP server (optional)
7. 🔄 Integrate with Claude Desktop (optional)

## Troubleshooting

### "PINECONE_INDEX_HOST not set"
- Make sure you copied the full index host URL from Pinecone dashboard
- Format: `https://your-index-name.svc.region.pinecone.io`

### "Dimension mismatch"
- Ensure Pinecone index dimensions = 1536
- This matches OpenAI text-embedding-3-small output

### "Rate limit exceeded"
- Add longer sleep times between API calls
- Use smaller batch sizes

## Summary

Pinecone is a great alternative to Ragie for this use case:
- ✅ Free tier sufficient for documentation
- ✅ No upload restrictions
- ✅ Fast and reliable
- ✅ Easy to query
- ✅ Good for learning RAG concepts

**Ready to try it!** 🚀
