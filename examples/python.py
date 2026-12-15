import os

from crawlora_songkick import SongkickClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SongkickClient(api_key=api_key) as client:
    search = client.search(q='Radiohead', type='artists')
    print('search', search)
    filters = client.filters()
    print('filters', filters)
