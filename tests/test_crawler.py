from crawler.crawler import WebCrawler

crawler = WebCrawler()

results = crawler.crawl(
    "https://example.com"
)

print(results)