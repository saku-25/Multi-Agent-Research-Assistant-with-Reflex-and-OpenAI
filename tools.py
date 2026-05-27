import os
from dotenv import load_dotenv
from olostep import Olostep
from agents import function_tool
from utils import OlostepError, compact_json, normalize_search_links

load_dotenv()
client = Olostep(api_key=os.getenv("OLOSTEP_API_KEY"))

@function_tool
async def search_with_scrape(query: str, depth: int = 1, limit: int = 5) -> str:
    """Search the web and scrape returned links. Depth 1 is a standard search. Depth 3 pulls massive context."""
    try:
        # Our creative addition: If depth is higher, we pull way more sources and give the scraper more time.
        actual_limit = limit * depth
        search = client.searches.create(
            query=query, 
            limit=actual_limit, 
            scrape_options={"formats": ["markdown"], "timeout": 30 * depth}
        )
        
        # Using our robust normalizer and JSON compactor
        data = search.model_dump() if hasattr(search, "model_dump") else vars(search)
        normalized_results = normalize_search_links(data.get("links", []), limit=actual_limit)
        
        return compact_json({"query": query, "results": normalized_results}, max_chars=12000)
        
    except Exception as exc:
        raise OlostepError(f"Olostep Search with Scrape failed: {exc}") from exc