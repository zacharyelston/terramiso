#!/usr/bin/env python3
"""
Advanced Ragie docs scraper with multiple strategies
Supports: sitemap.xml, OpenAPI/Swagger, and crawling
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
from pathlib import Path
import json
import xml.etree.ElementTree as ET
from dotenv import load_dotenv

load_dotenv()


class AdvancedRagieDocsScraper:
    def __init__(self):
        self.api_key = os.getenv("RAGIE_API_KEY")
        self.base_url = "https://docs.ragie.ai"
        self.docs = []
        
        if not self.api_key:
            raise ValueError("RAGIE_API_KEY not set")
    
    def scrape_from_sitemap(self):
        """Try to get URLs from sitemap.xml"""
        sitemap_urls = [
            f"{self.base_url}/sitemap.xml",
            f"{self.base_url}/sitemap_index.xml",
        ]
        
        for sitemap_url in sitemap_urls:
            try:
                print(f"Trying sitemap: {sitemap_url}")
                response = requests.get(sitemap_url, timeout=10)
                
                if response.status_code == 200:
                    root = ET.fromstring(response.content)
                    
                    # Handle namespace
                    ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
                    urls = root.findall('.//ns:loc', ns)
                    
                    if not urls:
                        # Try without namespace
                        urls = root.findall('.//loc')
                    
                    url_list = [url.text for url in urls]
                    print(f"  ✅ Found {len(url_list)} URLs in sitemap")
                    return url_list
                    
            except Exception as e:
                print(f"  ❌ Failed: {e}")
        
        return []
    
    def scrape_openapi_spec(self):
        """Try to get OpenAPI/Swagger spec"""
        spec_urls = [
            "https://api.ragie.ai/openapi.json",
            "https://api.ragie.ai/swagger.json",
            "https://api.ragie.ai/api-docs",
            f"{self.base_url}/openapi.json",
        ]
        
        for spec_url in spec_urls:
            try:
                print(f"Trying OpenAPI spec: {spec_url}")
                response = requests.get(spec_url, timeout=10)
                
                if response.status_code == 200:
                    spec = response.json()
                    print(f"  ✅ Found OpenAPI spec")
                    return spec
                    
            except Exception as e:
                print(f"  ❌ Failed: {e}")
        
        return None
    
    def convert_openapi_to_markdown(self, spec):
        """Convert OpenAPI spec to markdown documentation"""
        if not spec:
            return []
        
        docs = []
        
        # API Overview
        overview = f"""# {spec.get('info', {}).get('title', 'API Documentation')}

**Version**: {spec.get('info', {}).get('version', 'N/A')}

## Description

{spec.get('info', {}).get('description', 'No description available')}

## Base URL

{spec.get('servers', [{}])[0].get('url', 'N/A') if spec.get('servers') else 'N/A'}
"""
        
        docs.append({
            'title': 'API Overview',
            'content': overview,
            'source': 'OpenAPI Spec'
        })
        
        # Endpoints
        paths = spec.get('paths', {})
        for path, methods in paths.items():
            for method, details in methods.items():
                if method.upper() not in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                    continue
                
                title = f"{method.upper()} {path}"
                summary = details.get('summary', 'No summary')
                description = details.get('description', 'No description')
                
                # Parameters
                params_md = ""
                if details.get('parameters'):
                    params_md = "\n## Parameters\n\n"
                    for param in details['parameters']:
                        params_md += f"- **{param.get('name')}** ({param.get('in')}): {param.get('description', 'N/A')}\n"
                
                # Request body
                request_md = ""
                if details.get('requestBody'):
                    request_md = "\n## Request Body\n\n"
                    content = details['requestBody'].get('content', {})
                    for content_type, schema_info in content.items():
                        request_md += f"**Content-Type**: {content_type}\n\n"
                        if schema_info.get('schema'):
                            request_md += f"```json\n{json.dumps(schema_info['schema'], indent=2)}\n```\n"
                
                # Responses
                responses_md = "\n## Responses\n\n"
                for status, response_info in details.get('responses', {}).items():
                    responses_md += f"### {status}\n\n"
                    responses_md += f"{response_info.get('description', 'No description')}\n\n"
                
                content = f"""# {title}

{summary}

## Description

{description}

{params_md}

{request_md}

{responses_md}
"""
                
                docs.append({
                    'title': title,
                    'content': content,
                    'source': 'OpenAPI Spec',
                    'endpoint': path,
                    'method': method.upper()
                })
        
        return docs
    
    def scrape_page_content(self, url):
        """Scrape content from a single page"""
        try:
            print(f"  Scraping: {url}")
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Try to find main content
            content = (
                soup.find('main') or
                soup.find('article') or
                soup.find(class_='content') or
                soup.find(id='content') or
                soup.body
            )
            
            if content:
                title = soup.find('h1')
                title_text = title.get_text().strip() if title else urlparse(url).path
                
                text_content = content.get_text(separator='\n', strip=True)
                
                return {
                    'title': title_text,
                    'content': text_content,
                    'source': url
                }
        
        except Exception as e:
            print(f"    ❌ Error: {e}")
        
        return None
    
    def save_and_upload(self, docs, partition="ragie-docs", output_dir="ragie_docs"):
        """Save docs as markdown and upload to Ragie"""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        print(f"\n💾 Saving {len(docs)} documents...")
        
        uploaded = 0
        failed = 0
        
        for i, doc in enumerate(docs):
            # Save to markdown
            filename = f"{i:03d}_{doc['title'][:50]}.md"
            filename = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in filename)
            filename = filename.replace(' ', '_') + '.md'
            
            filepath = output_path / filename
            
            md_content = f"""# {doc['title']}

**Source**: {doc.get('source', 'Unknown')}

---

{doc['content']}
"""
            
            filepath.write_text(md_content, encoding='utf-8')
            
            # Upload to Ragie
            try:
                with open(filepath, 'rb') as f:
                    files = {'file': (filepath.name, f, 'text/markdown')}
                    data = {
                        'partition': partition,
                        'mode': 'fast',
                        'metadata': json.dumps({
                            'source': doc.get('source', 'docs.ragie.ai'),
                            'type': 'documentation',
                            'endpoint': doc.get('endpoint', ''),
                            'method': doc.get('method', '')
                        })
                    }
                    
                    response = requests.post(
                        "https://api.ragie.ai/documents",
                        headers={"Authorization": f"Bearer {self.api_key}"},
                        files=files,
                        data=data,
                        timeout=60
                    )
                    
                    if response.status_code in [200, 201]:
                        uploaded += 1
                        print(f"  ✅ {filepath.name}")
                    else:
                        failed += 1
                        print(f"  ❌ {filepath.name}: {response.status_code}")
                
                time.sleep(1)
                
            except Exception as e:
                failed += 1
                print(f"  ❌ {filepath.name}: {e}")
        
        print(f"\n{'='*60}")
        print(f"Summary: ✅ {uploaded} uploaded, ❌ {failed} failed")
        print(f"{'='*60}")
        
        return uploaded, failed


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Advanced Ragie docs scraper")
    parser.add_argument('--partition', default='ragie-docs', help='Ragie partition')
    parser.add_argument('--output-dir', default='ragie_docs', help='Output directory')
    parser.add_argument('--max-pages', type=int, default=50, help='Max pages to scrape')
    
    args = parser.parse_args()
    
    print("="*60)
    print("Advanced Ragie Documentation Scraper")
    print("="*60)
    
    scraper = AdvancedRagieDocsScraper()
    all_docs = []
    
    # Strategy 1: Try OpenAPI spec
    print("\n📋 Strategy 1: OpenAPI Specification")
    spec = scraper.scrape_openapi_spec()
    if spec:
        docs = scraper.convert_openapi_to_markdown(spec)
        all_docs.extend(docs)
        print(f"  ✅ Generated {len(docs)} docs from OpenAPI spec")
    
    # Strategy 2: Try sitemap
    print("\n🗺️  Strategy 2: Sitemap")
    urls = scraper.scrape_from_sitemap()
    if urls:
        print(f"  📥 Scraping {min(len(urls), args.max_pages)} pages...")
        for url in urls[:args.max_pages]:
            doc = scraper.scrape_page_content(url)
            if doc:
                all_docs.append(doc)
            time.sleep(0.5)
    
    # Strategy 3: Manual key pages
    if not all_docs:
        print("\n📝 Strategy 3: Manual key pages")
        key_pages = [
            "https://docs.ragie.ai",
            "https://docs.ragie.ai/docs/quickstart",
            "https://docs.ragie.ai/docs/api-reference",
            "https://docs.ragie.ai/docs/retrievals",
            "https://docs.ragie.ai/docs/documents",
            "https://docs.ragie.ai/docs/partitions",
        ]
        
        for url in key_pages:
            doc = scraper.scrape_page_content(url)
            if doc:
                all_docs.append(doc)
            time.sleep(0.5)
    
    print(f"\n📊 Total documents collected: {len(all_docs)}")
    
    if all_docs:
        scraper.save_and_upload(all_docs, args.partition, args.output_dir)
        print("\n🎉 Done! Ragie docs are now in Ragie!")
    else:
        print("\n⚠️  No documents collected. Try manual scraping.")


if __name__ == "__main__":
    main()
