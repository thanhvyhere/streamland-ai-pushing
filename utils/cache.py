from cachetools import LRUCache

model_cache = LRUCache(maxsize=3)