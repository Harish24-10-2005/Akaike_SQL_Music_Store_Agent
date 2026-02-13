
import re
import sqlite3
from typing import Optional
from langchain_core.tools import tool
from DataBase.setup import db, get_sqlite_connection

@tool
def get_schema(table_names: Optional[list[str]] = None) -> str:
    """Get the schema for database tables. Call this first to see what's available."""
    all_tables = db.get_usable_table_names()
    targets = table_names if table_names else all_tables

    invalid = [t for t in targets if t not in all_tables]
    if invalid:
        return f"Can't find these tables: {invalid}. Available tables: {all_tables}"

    parts: list[str] = []
    for t in targets:
        info = db.get_table_info_no_throw([t])
        parts.append(info)

    relationships = (
        "\n\n── KEY RELATIONSHIPS ──\n"
        "• Artist.ArtistId  →  Album.ArtistId\n"
        "• Album.AlbumId    →  Track.AlbumId\n"
        "• Track.GenreId    →  Genre.GenreId\n"
        "• Track.MediaTypeId→  MediaType.MediaTypeId\n"
        "• Customer.CustomerId    → Invoice.CustomerId\n"
        "• Invoice.InvoiceId      → InvoiceLine.InvoiceId\n"
        "• InvoiceLine.TrackId    → Track.TrackId\n"
        "• Customer.SupportRepId  → Employee.EmployeeId\n"
        "• Employee.ReportsTo     → Employee.EmployeeId  (self-ref)\n"
        "• PlaylistTrack.PlaylistId → Playlist.PlaylistId\n"
        "• PlaylistTrack.TrackId    → Track.TrackId\n"
    )
    return "\n\n".join(parts) + relationships



_DANGEROUS = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|CREATE|TRUNCATE|REPLACE)\b",
    re.IGNORECASE,
)


@tool
def validate_sql(query: str) -> str:
    """Check if SQL is safe and valid. Returns 'VALID' or an error message."""
    query = query.strip().rstrip(";")

    match = _DANGEROUS.search(query)
    if match:
        return f"Nope - can't use {match.group()} operations. Stick to SELECT queries."

    if not query.upper().startswith("SELECT"):
        return "Only SELECT queries allowed."

    conn = get_sqlite_connection()
    try:
        conn.execute(f"EXPLAIN {query}")
    except sqlite3.Error as exc:
        return f"Syntax error: {exc}"
    finally:
        conn.close()
    if "LIMIT" not in query.upper():
        return "Valid, but you might want to add a LIMIT"
    return "Valid"


@tool
def execute_sql(query: str) -> str:
    """Run a SELECT query and return the results."""
    query = query.strip().rstrip(";")

    if _DANGEROUS.search(query):
        return "Only SELECT queries allowed."

    try:
        raw = db.run(query)  
    except Exception as exc:
        return f"Query failed: {exc}. Check your table/column names with get_schema."

    if not raw or raw.strip() == "[]":
        return "No results found."

    return raw

@tool
def format_results(question: str, sql_query: str, raw_results: str) -> str:
    """Format query results into a readable answer."""
    return (
        f"Question: {question}\n"
        f"SQL Used:\n```sql\n{sql_query}\n```\n"
        f"Results:\n{raw_results}\n"
    )
