# Scrapy settings for actor_scraper project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html


BOT_NAME = "actor_scraper"

SPIDER_MODULES = ["actor_scraper.spiders"]
NEWSPIDER_MODULE = "actor_scraper.spiders"

# Be polite — don't hammer servers
DOWNLOAD_DELAY = 0
CONCURRENT_REQUESTS = 16
RANDOMIZE_DOWNLOAD_DELAY = True
AUTOTHROTTLE_ENABLED = True

# Identify your bot honestly
USER_AGENT = "hw4-scraper (educational project)"

# Respect robots.txt
ROBOTSTXT_OBEY = True

ITEM_PIPELINES = {
    "actor_scraper.pipelines.JsonlWriterPipeline": 300,
}

# Avoid duplicate requests
DUPEFILTER_CLASS = "scrapy.dupefilters.RFPDupeFilter"

REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"
