"""
Audio Copilot IPP

Criação da estrutura do banco de dados.
"""


def create_tables(db):
    """
    Cria todas as tabelas do sistema.
    """

    # ==================================================
    # PRESETS
    # ==================================================

    db.execute("""
        CREATE TABLE IF NOT EXISTS presets (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            category TEXT,

            preset_type TEXT,

            description TEXT,

            favorite INTEGER DEFAULT 0,

            tags TEXT,

            active INTEGER DEFAULT 1,

            created_at TEXT,

            updated_at TEXT

        )
    """)

    # ==================================================
    # CHANNELS
    # ==================================================

    db.execute("""
        CREATE TABLE IF NOT EXISTS channels (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            number INTEGER NOT NULL,

            name TEXT NOT NULL,

            color TEXT,

            group_name TEXT,

            input_type TEXT,

            profile_id INTEGER,

            equipment_id INTEGER

        )
    """)

    # ==================================================
    # PROJECTS
    # ==================================================

    db.execute("""
        CREATE TABLE IF NOT EXISTS projects (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            category TEXT,

            description TEXT,

            location TEXT,

            responsible TEXT,

            notes TEXT,

            favorite INTEGER DEFAULT 0,

            tags TEXT,

            active INTEGER DEFAULT 1,

            created_at TEXT,

            updated_at TEXT

        )
    """)

    # ==================================================
    # EVENTS
    # ==================================================

    db.execute("""
        CREATE TABLE IF NOT EXISTS events (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            project_id INTEGER,

            name TEXT NOT NULL,

            description TEXT,

            event_date TEXT,

            event_time TEXT,

            location TEXT,

            operator TEXT,

            status TEXT,

            notes TEXT,

            favorite INTEGER DEFAULT 0,

            tags TEXT,

            active INTEGER DEFAULT 1,

            created_at TEXT,

            updated_at TEXT,

            FOREIGN KEY(project_id)
                REFERENCES projects(id)

        )
    """)

    # ==================================================
    # EQUIPMENTS
    # ==================================================

    db.execute("""
        CREATE TABLE IF NOT EXISTS equipments (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            category TEXT,

            manufacturer TEXT,

            model TEXT,

            serial_number TEXT,

            asset_number TEXT,

            location TEXT,

            description TEXT,

            notes TEXT,

            favorite INTEGER DEFAULT 0,

            tags TEXT,

            active INTEGER DEFAULT 1,

            created_at TEXT,

            updated_at TEXT

        )
    """)