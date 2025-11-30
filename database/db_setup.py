import sqlite3
from pathlib import Path

# Path to where the database file will be stored.
# Keeping it in the same directory as this script makes things tidy and easy to reference.
DB_PATH = Path(__file__).resolve().parent / "sniffer.db"


def initialise_database():
    """
    Sets up the SQLite database for the upgraded sniffer.
    Creates the file if it doesn’t exist and sets up the main packets table.

    This is only storing packet *metadata* because the project is designed
    for safe, ethical educational use — not full payload inspection.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create the table to store packet metadata.
    # This keeps things simple and avoids collecting any sensitive data.
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS packets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            src_ip TEXT NOT NULL,
            dst_ip TEXT NOT NULL,
            protocol TEXT NOT NULL,
            length INTEGER NOT NULL
        );
        """
    )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    # Running this file directly will set up the DB straight away.
    # Handy for testing and for the CS302.2 work-in-progress screenshots.
    initialise_database()
    print(f"Database initialised at: {DB_PATH}")
