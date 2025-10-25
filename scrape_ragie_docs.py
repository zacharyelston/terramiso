#!/usr/bin/env python3
"""
Scrape Ragie API documentation and upload to Ragie for RAG
Creates a self-documenting Ragie knowledge base!
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
from pathlib import Path
import json
from dotenv import load_dotenv

load_dotenv()

class RagieDocsScraper:
    def __init__(self, base_url="https://docs.ragie.ai"):
        self.base_url = base_url
        self.visited_urls = set()
        self.docs_content = []
        self.api_key = os.getenv("RAGIE_API_KEY")
        
        if not self.api_key:
            raise ValueError("RAGIE_API_KEY not set in environment")
    
    def is_valid_url(self, url):
        """Check if URL is within docs.ragie.ai domain"""
        parsed = urlparse(url)
        return parsed.netloc == "docs.ragie.ai"
    
    def scrape_page(self, url):
        """Scrape a single documentation page"""
        if url in self.visited_urls:
            return
        
        print(f"Scraping: {url}")
        self.visited_urls.add(url)
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract main content (adjust selectors based on actual site structure)
            # Common documentation site selectors
            content_selectors = [
                'main',
                'article',
                '.content',
                '.documentation',
                '#content',
                '.markdown-body',
                '[role="main"]'
            ]
            
            content = None
            for selector in content_selectors:
                content = soup.select_one(selector)
                if content:
                    break
            
            if not content:
                content = soup.body
            
            if content:
                # Extract title
                title = soup.find('h1')
                title_text = title.get_text().strip() if title else urlparse(url).path
                
                # Extract text content
                text_content = content.get_text(separator='\n', strip=True)
                
                # Store document
                self.docs_content.append({
                    'url': url,
                    'title': title_text,
                    'content': text_content,
                    'html': str(content)
                })
                
                # Find all links on the page
                links = content.find_all('a', href=True)
                for link in links:
                    next_url = urljoin(url, link['href'])
                    # Remove fragments
                    next_url = next_url.split('#')[0]
                    
                    if self.is_valid_url(next_url) and next_url not in self.visited_urls:
                        time.sleep(0.5)  # Be polite
                        self.scrape_page(next_url)
            
        except Exception as e:
            print(f"Error scraping {url}: {e}")
    
    def save_to_markdown(self, output_dir="ragie_docs"):
        """Save scraped content as markdown files"""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        for i, doc in enumerate(self.docs_content):
            # Create filename from title
            filename = f"{i:03d}_{doc['title'][:50]}.md"
            # Clean filename
            filename = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in filename)
            filename = filename.replace(' ', '_') + '.md'
            
            filepath = output_path / filename
            
            # Create markdown content
            md_content = f"""# {doc['title']}

**Source**: {doc['url']}

---

{doc['content']}
"""
            
            filepath.write_text(md_content, encoding='utf-8')
            print(f"Saved: {filepath}")
        
        return output_path
    
    def upload_to_ragie(self, markdown_dir, partition="ragie-docs"):
        """Upload markdown files to Ragie"""
        print(f"\nUploading to Ragie partition: {partition}")
        
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        
        uploaded = 0
        failed = 0
        
        for md_file in Path(markdown_dir).glob("*.md"):
            try:
                print(f"Uploading: {md_file.name}")
                
                with open(md_file, 'rb') as f:
                    files = {'file': (md_file.name, f, 'text/markdown')}
                    data = {
                        'partition': partition,
                        'mode': 'fast',
                        'metadata': json.dumps({
                            'source': 'docs.ragie.ai',
                            'type': 'documentation'
                        })
                    }
                    
                    response = requests.post(
                        "https://api.ragie.ai/documents",
                        headers=headers,
                        files=files,
                        data=data,
                        timeout=60
                    )
                    
                    if response.status_code in [200, 201]:
                        uploaded += 1
                        print(f"  ✅ Uploaded successfully")
                    else:
                        failed += 1
                        print(f"  ❌ Failed: {response.status_code} - {response.text}")
                
                time.sleep(1)  # Rate limiting
                
            except Exception as e:
                failed += 1
                print(f"  ❌ Error: {e}")
        
        print(f"\n{'='*60}")
        print(f"Upload Summary:")
        print(f"  ✅ Successful: {uploaded}")
        print(f"  ❌ Failed: {failed}")
        print(f"  📊 Total: {uploaded + failed}")
        print(f"{'='*60}")
        
        return uploaded, failed


def main():
    """Main execution"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Scrape Ragie docs and upload to Ragie")
    parser.add_argument('--start-url', default='https://docs.ragie.ai',
                        help='Starting URL to scrape')
    parser.add_argument('--output-dir', default='ragie_docs',
                        help='Directory to save markdown files')
    parser.add_argument('--partition', default='ragie-docs',
                        help='Ragie partition to upload to')
    parser.add_argument('--max-pages', type=int, default=50,
                        help='Maximum pages to scrape')
    parser.add_argument('--skip-upload', action='store_true',
                        help='Skip uploading to Ragie (just scrape)')
    
    args = parser.parse_args()
    
    print("="*60)
    print("Ragie Documentation Scraper")
    print("="*60)
    print(f"Start URL: {args.start_url}")
    print(f"Output Dir: {args.output_dir}")
    print(f"Partition: {args.partition}")
    print(f"Max Pages: {args.max_pages}")
    print("="*60)
    
    # Initialize scraper
    scraper = RagieDocsScraper(args.start_url)
    
    # Scrape documentation
    print("\n📥 Scraping documentation...")
    scraper.scrape_page(args.start_url)
    
    # Limit pages
    if len(scraper.docs_content) > args.max_pages:
        print(f"\n⚠️  Limiting to {args.max_pages} pages")
        scraper.docs_content = scraper.docs_content[:args.max_pages]
    
    print(f"\n✅ Scraped {len(scraper.docs_content)} pages")
    
    # Save to markdown
    print(f"\n💾 Saving to markdown...")
    output_path = scraper.save_to_markdown(args.output_dir)
    print(f"✅ Saved to: {output_path}")
    
    # Upload to Ragie
    if not args.skip_upload:
        print(f"\n📤 Uploading to Ragie...")
        uploaded, failed = scraper.upload_to_ragie(output_path, args.partition)
        
        if uploaded > 0:
            print(f"\n🎉 Success! Ragie docs are now in Ragie!")
            print(f"\nTry querying:")
            print(f'  "How do I use the Ragie API?"')
            print(f'  "What are the retrieval parameters?"')
            print(f'  "How do I upload documents to Ragie?"')
    else:
        print(f"\n⏭️  Skipping upload (--skip-upload flag set)")
    
    print("\n✨ Done!")


if __name__ == "__main__":
    main()
