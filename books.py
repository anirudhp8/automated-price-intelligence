import json
from datetime import datetime, timezone
from pathlib import Path

import scrapy
from scrapy.exceptions import DropItem


class Book(scrapy.Item):
    fields = {
        key: scrapy.Field()
        for key in "source timestamp upc title url category raw_price excluding tax availability_raw stock rating description reviews".split()
    }


def record(name, data):
    Path("output").mkdir(exist_ok=True)
    with open("output/" + name + ".jsonl", "a", encoding="utf8") as stream:
        print(json.dumps(data), file=stream)


class Validate:
    @classmethod
    def from_crawler(cls, crawler):
        pipeline = cls()
        pipeline.crawler = crawler
        return pipeline

    def process_item(self, item):
        spider = self.crawler.spider
        if not item["upc"] or not item["raw_price"] or item["upc"] in spider.seen:
            spider.failure("Incomplete or duplicate detail")
            raise DropItem("Invalid item")
        spider.seen.add(item["upc"])
        record(spider.source, dict(item))
        return item


class Books(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]

    def __init__(self, live="0", limit="0", **kwargs):
        super().__init__(**kwargs)
        self.source = "Collected" if live == "1" else "Fixture"
        self.start_urls = [
            "https://books.toscrape.com/"
            if live == "1"
            else Path("fixtures/index.html").resolve().as_uri()
        ]
        if self.source == "Fixture":
            self.allowed_domains = []
        self.remaining = int(limit) or None
        if self.remaining is not None and self.remaining < 0:
            raise ValueError("limit must be nonnegative")
        self.failures = 0
        self.seen = set()
        self.timestamp = datetime.now(timezone.utc).isoformat()

    async def start(self):
        for url in self.start_urls:
            yield scrapy.Request(url, errback=self.failure)

    def failure(self, error):
        self.failures += 1
        self.logger.warning("%s", error)
        record("errors", dict(source=self.source, timestamp=self.timestamp, error=str(error)))

    def parse(self, response):
        for link in response.css("article h3 a::attr(href)").getall():
            if self.remaining == 0:
                return
            if self.remaining is not None:
                self.remaining -= 1
            yield response.follow(link, self.detail, errback=self.failure)
        nxt = response.css("li.next a::attr(href)").get()
        if nxt and self.remaining != 0:
            yield response.follow(nxt, self.parse, errback=self.failure)

    def detail(self, response):
        data = {
            row.css("th::text").get(): row.css("td::text").get() for row in response.css("table tr")
        }
        yield Book(
            source=self.source,
            timestamp=self.timestamp,
            upc=data.get("UPC"),
            title=response.css("h1::text").get(),
            url=response.url if self.source == "Collected" else response.url.split("/")[-1],
            category=response.css("ul.breadcrumb a::text").getall()[-1:]
            and response.css("ul.breadcrumb a::text").getall()[-1]
            or "Unknown",
            raw_price=data.get("Price (incl. tax)"),
            excluding=data.get("Price (excl. tax)"),
            tax=data.get("Tax"),
            availability_raw=data.get("Availability"),
            stock=0
            if "out of stock" in data.get("Availability", "").lower()
            else response.css("table td::text").re_first(r"(\d+) available"),
            rating=response.css(".star-rating::attr(class)").get("Unknown").split()[-1],
            description=response.css("#product_description + p::text").get(),
            reviews=data.get("Number of reviews"),
        )

    def closed(self, reason):
        record(
            "runs",
            dict(
                source=self.source,
                timestamp=self.timestamp,
                count=len(self.seen),
                reason=reason,
                failed=self.failures,
            ),
        )
