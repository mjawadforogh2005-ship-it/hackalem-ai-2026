import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

TIMEOUT = 10.0


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=5))
def fetch_weather(city: str) -> str:
    """Fetch current weather for a city using a free public API."""
    try:
        # استفاده از wttr.in (رایگان، بدون API key)
        url = f"https://wttr.in/{city}?format=3"
        r = httpx.get(url, timeout=TIMEOUT)
        r.raise_for_status()
        return r.text.strip()
    except httpx.TimeoutException:
        return f"Timeout while fetching weather for {city}"
    except Exception as e:
        return f"Weather API error: {e}"


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=5))
def fetch_country_info(country: str) -> str:
    """Fetch basic country info using restcountries.com."""
    try:
        url = f"https://restcountries.com/v3.1/name/{country}?fields=name,capital,population,region"
        r = httpx.get(url, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json()
        if not data:
            return f"No data for {country}"
        c = data[0]
        return (
            f"{c['name']['common']} | Capital: {c.get('capital', ['N/A'])[0]} | "
            f"Population: {c.get('population', 'N/A')} | Region: {c.get('region', 'N/A')}"
        )
    except httpx.TimeoutException:
        return f"Timeout while fetching info for {country}"
    except Exception as e:
        return f"Country API error: {e}"