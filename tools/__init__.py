from .calculator import calculate
from .database_tool import save_note, list_notes
from .business_tool import generate_report
from .external_api import fetch_weather, fetch_country_info

ALL_TOOLS = [
    calculate,
    save_note,
    list_notes,
    generate_report,
    fetch_weather,
    fetch_country_info,
]