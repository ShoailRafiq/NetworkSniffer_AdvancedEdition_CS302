import sqlite3
from pathlib import Path

# Point to the same database file created in db_setup.py
DB_PATH = Path(__file__).resolve().parent / "sniffer.db"


def log_packet(timestamp: str, src_ip: str, dst_ip: str, protocol: str, length: int) -> None:
    """
    Save a single packet's metadata into the SQLite database.

    This is kept really simple on purpose:
    - Only metadata is stored (no payloads).
    - Fits the educational and ethical goals of the project.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO packets (timestamp, src_ip, dst_ip, protocol, length)
        VALUES (?, ?, ?, ?, ?)
        """,
        (timestamp, src_ip, dst_ip, protocol, length),
    )

    conn.commit()
    conn.close()
