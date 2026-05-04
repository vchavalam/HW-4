# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html


import scrapy

class CoActorItem(scrapy.Item):
    seed_actor  = scrapy.Field()
    movie_title = scrapy.Field()
    co_actor    = scrapy.Field()
    source      = scrapy.Field()
    year        = scrapy.Field()
    director    = scrapy.Field()
    genre       = scrapy.Field()
