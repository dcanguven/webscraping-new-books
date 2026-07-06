import scrapy


class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["dr.com.tr"]
    start_urls = ["https://www.dr.com.tr/kategori_/kitap/en-yeniler/10001/3"]

    def parse(self, response):
        books = response.css("div.prd-wrapper")

        for book in books:
            name = book.css("div.prd-infos h3.seo-heading a::attr(title)").get()
            author = book.css("div.prd-infos a.who::text").get()
            price = book.css("div.prd-price::text").get()
            campaign_price = book.css("div.campaign-price span:not(.campaign-price-old)::text").get()
            final_price = price or campaign_price
            publisher = book.css("a.prd-publisher::text").get()

            yield {
                "name": name.strip() if name else None,
                "author": author.strip() if author else None,
                "price": final_price.strip() if final_price and final_price.strip() else None,
                "publisher": publisher.strip() if publisher else None,
            }

        next_page = response.css("li.pagination-next a::attr(href)").get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)