#!/usr/bin/env python3
"""
Scrape Ragie API documentation and upload to Pinecone
Alternative to Ragie for self-documenting RAG
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
from pathlib import Path
import json
from dotenv import load_dotenv
import hashlib

load_dotenv()


class PineconeDocsScraper:
    def __init__(self):
        self.pinecone_api_key = os.getenv("PINECONE_API_KEY")
        self.pinecone_environment = os.getenv("PINECONE_ENVIRONMENT", "us-east-1")
        self.pinecone_index = os.getenv("PINECONE_INDEX", "ragie-docs")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        
        if not self.pinecone_api_key:
            raise ValueError("PINECONE_API_KEY not set in environment")
        if not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY not set for embeddings")
        
        self.docs = []
    
    def scrape_openapi_spec(self):
        """Get OpenAPI spec from Ragie API"""
        spec_urls = [
            "https://api.ragie.ai/openapi.json",
            "https://api.ragie.ai/swagger.json",
        ]
        
        for spec_url in spec_urls:
            try:
                print(f"Trying OpenAPI spec: {spec_url}")
                response = requests.get(spec_url, timeout=10)
                
                if response.status_code == 200:
                    spec = response.json()
                    print(f"  ✅ Found OpenAPI spec with {len(spec.get('paths', {}))} endpoints")
                    return spec
                    
            except Exception as e:
                print(f"  ❌ Failed: {e}")
        
        return None
    
    def convert_openapi_to_docs(self, spec):
        """Convert OpenAPI spec to document chunks"""
        if not spec:
            return []
        
        docs = []
        
        # API Overview
        overview = {
            'id': 'api-overview',
            'title': spec.get('info', {}).get('title', 'API Documentation'),
            'content': f"""# {spec.get('info', {}).get('title', 'API Documentation')}

Version: {spec.get('info', {}).get('version', 'N/A')}

## Description

{spec.get('info', {}).get('description', 'No description available')}

## Base URL

{spec.get('servers', [{}])[0].get('url', 'N/A') if spec.get('servers') else 'N/A'}
""",
            'metadata': {
                'type': 'overview',
                'source': 'openapi',
                'version': spec.get('info', {}).get('version', 'N/A')
            }
        }
        docs.append(overview)
        
        # Endpoints
        paths = spec.get('paths', {})
        for path, methods in paths.items():
            for method, details in methods.items():
                if method.upper() not in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                    continue
                
                endpoint_id = hashlib.md5(f"{method}{path}".encode()).hexdigest()
                
                title = f"{method.upper()} {path}"
                summary = details.get('summary', 'No summary')
                description = details.get('description', 'No description')
                
                # Build comprehensive content
                content_parts = [
                    f"# {title}",
                    f"\n## Summary\n{summary}",
                    f"\n## Description\n{description}"
                ]
                
                # Parameters
                if details.get('parameters'):
                    content_parts.append("\n## Parameters\n")
                    for param in details['parameters']:
                        param_type = param.get('schema', {}).get('type', 'unknown')
                        required = "required" if param.get('required') else "optional"
                        content_parts.append(
                            f"- **{param.get('name')}** ({param.get('in')}, {param_type}, {required}): "
                            f"{param.get('description', 'N/A')}"
                        )
                
                # Request body
                if details.get('requestBody'):
                    content_parts.append("\n## Request Body\n")
                    content = details['requestBody'].get('content', {})
                    for content_type, schema_info in content.items():
                        content_parts.append(f"**Content-Type**: {content_type}\n")
                        if schema_info.get('schema'):
                            content_parts.append(f"```json\n{json.dumps(schema_info['schema'], indent=2)}\n```")
                
                # Responses
                content_parts.append("\n## Responses\n")
                for status, response_info in details.get('responses', {}).items():
                    content_parts.append(f"\n### {status}\n{response_info.get('description', 'No description')}")
                
                doc = {
                    'id': endpoint_id,
                    'title': title,
                    'content': '\n'.join(content_parts),
                    'metadata': {
                        'type': 'endpoint',
                        'source': 'openapi',
                        'method': method.upper(),
                        'path': path,
                        'summary': summary
                    }
                }
                docs.append(doc)
        
        return docs
    
    def scrape_docs_pages(self):
        """Scrape key documentation pages"""
        key_pages = [
            ("https://docs.ragie.ai", "Home"),
            ("https://docs.ragie.ai/docs/quickstart", "Quickstart"),
            ("https://docs.ragie.ai/docs/api-reference", "API Reference"),
            ("https://docs.ragie.ai/docs/retrievals", "Retrievals"),
            ("https://docs.ragie.ai/docs/documents", "Documents"),
            ("https://docs.ragie.ai/docs/partitions", "Partitions"),
        ]
        
        docs = []
        
        for url, title in key_pages:
            try:
                print(f"  Scraping: {title}")
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Remove unwanted elements
                for element in soup(["script", "style", "nav", "footer", "header"]):
                    element.decompose()
                
                # Find main content
                content = (
                    soup.find('main') or
                    soup.find('article') or
                    soup.find(class_='content') or
                    soup.body
                )
                
                if content:
                    text_content = content.get_text(separator='\n', strip=True)
                    
                    doc_id = hashlib.md5(url.encode()).hexdigest()
                    
                    docs.append({
                        'id': doc_id,
                        'title': title,
                        'content': text_content,
                        'metadata': {
                            'type': 'documentation',
                            'source': url,
                            'category': 'guide'
                        }
                    })
                
                time.sleep(0.5)
                
            except Exception as e:
                print(f"    ❌ Error: {e}")
        
        return docs
    
    def generate_embeddings(self, texts):
        """Generate embeddings using OpenAI"""
        print(f"Generating embeddings for {len(texts)} texts...")
        
        headers = {
            "Authorization": f"Bearer {self.openai_api_key}",
            "Content-Type": "application/json"
        }
        
        # Batch texts (OpenAI allows up to 2048 texts per request)
        batch_size = 100
        all_embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            
            payload = {
                "input": batch,
                "model": "text-embedding-3-small"  # Cheaper and faster
            }
            
            try:
                response = requests.post(
                    "https://api.openai.com/v1/embeddings",
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    embeddings = [item['embedding'] for item in result['data']]
                    all_embeddings.extend(embeddings)
                    print(f"  ✅ Generated {len(embeddings)} embeddings")
                else:
                    print(f"  ❌ Failed: {response.status_code} - {response.text}")
                    return None
                
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"  ❌ Error: {e}")
                return None
        
        return all_embeddings
    
    def upload_to_pinecone(self, docs):
        """Upload documents to Pinecone"""
        print(f"\n📤 Uploading {len(docs)} documents to Pinecone...")
        
        # Generate embeddings
        texts = [doc['content'] for doc in docs]
        embeddings = self.generate_embeddings(texts)
        
        if not embeddings:
            print("❌ Failed to generate embeddings")
            return 0, len(docs)
        
        # Prepare vectors for Pinecone
        vectors = []
        for i, (doc, embedding) in enumerate(zip(docs, embeddings)):
            vector = {
                'id': doc['id'],
                'values': embedding,
                'metadata': {
                    'title': doc['title'],
                    'content': doc['content'][:1000],  # Pinecone metadata limit
                    **doc['metadata']
                }
            }
            vectors.append(vector)
        
        # Upload to Pinecone
        headers = {
            "Api-Key": self.pinecone_api_key,
            "Content-Type": "application/json"
        }
        
        # Get index host (you'll need to set this)
        index_host = os.getenv("PINECONE_INDEX_HOST")
        if not index_host:
            print("⚠️  PINECONE_INDEX_HOST not set. Please set it in .env")
            print("   Format: https://your-index-name.svc.environment.pinecone.io")
            return 0, len(docs)
        
        # Upsert in batches
        batch_size = 100
        uploaded = 0
        failed = 0
        
        for i in range(0, len(vectors), batch_size):
            batch = vectors[i:i + batch_size]
            
            try:
                response = requests.post(
                    f"{index_host}/vectors/upsert",
                    headers=headers,
                    json={"vectors": batch},
                    timeout=30
                )
                
                if response.status_code == 200:
                    uploaded += len(batch)
                    print(f"  ✅ Uploaded batch {i//batch_size + 1} ({len(batch)} vectors)")
                else:
                    failed += len(batch)
                    print(f"  ❌ Failed batch: {response.status_code} - {response.text}")
                
                time.sleep(0.5)
                
            except Exception as e:
                failed += len(batch)
                print(f"  ❌ Error: {e}")
        
        return uploaded, failed


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Scrape Ragie docs to Pinecone")
    parser.add_argument('--output-dir', default='ragie_docs', help='Save markdown locally')
    parser.add_argument('--skip-upload', action='store_true', help='Skip Pinecone upload')
    
    args = parser.parse_args()
    
    print("="*60)
    print("Ragie Docs → Pinecone Scraper")
    print("="*60)
    
    scraper = PineconeDocsScraper()
    all_docs = []
    
    # Strategy 1: OpenAPI spec
    print("\n📋 Scraping OpenAPI Specification...")
    spec = scraper.scrape_openapi_spec()
    if spec:
        docs = scraper.convert_openapi_to_docs(spec)
        all_docs.extend(docs)
        print(f"  ✅ Converted {len(docs)} endpoint docs")
    
    # Strategy 2: Key documentation pages
    print("\n📝 Scraping documentation pages...")
    docs = scraper.scrape_docs_pages()
    all_docs.extend(docs)
    print(f"  ✅ Scraped {len(docs)} doc pages")
    
    print(f"\n📊 Total documents: {len(all_docs)}")
    
    # Save locally
    output_path = Path(args.output_dir)
    output_path.mkdir(exist_ok=True)
    
    for doc in all_docs:
        filename = f"{doc['id']}_{doc['title'][:30]}.md"
        filename = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in filename)
        filepath = output_path / filename
        
        md_content = f"""# {doc['title']}

**Type**: {doc['metadata'].get('type', 'unknown')}
**Source**: {doc['metadata'].get('source', 'unknown')}

---

{doc['content']}
"""
        filepath.write_text(md_content, encoding='utf-8')
    
    print(f"💾 Saved to: {output_path}")
    
    # Upload to Pinecone
    if not args.skip_upload:
        uploaded, failed = scraper.upload_to_pinecone(all_docs)
        
        print(f"\n{'='*60}")
        print(f"Upload Summary:")
        print(f"  ✅ Uploaded: {uploaded}")
        print(f"  ❌ Failed: {failed}")
        print(f"{'='*60}")
        
        if uploaded > 0:
            print("\n🎉 Success! Ragie docs are now in Pinecone!")
    
    print("\n✨ Done!")


if __name__ == "__main__":
    main()
