"""
Audio Copilot IPP

Dados iniciais (seed) do banco de dados.
"""


def seed_database(connection):
    """
    Insere os dados iniciais caso o banco esteja vazio.
    """

    cursor = connection.cursor()

    # Verifica se já existem presets
    cursor.execute("""
        SELECT COUNT(*)
        FROM presets
    """)

    count = cursor.fetchone()[0]

    if count > 0:
        return

    presets = [
        ("Violão Martin", "Violão", "Instrumento"),
        ("Pastor", "Voz", "Microfone"),
        ("Playback", "Playback", "Áudio"),
        ("Cajón", "Percussão", "Instrumento"),
        ("Teclado", "Teclado", "Instrumento"),
        ("Baixo", "Baixo", "Instrumento"),
        ("Bumbo", "Bateria", "Instrumento"),
        ("Caixa", "Bateria", "Instrumento"),
        ("Backing Vocal", "Voz", "Microfone"),
        ("Pregador", "Voz", "Microfone"),
    ]

    cursor.executemany("""
        INSERT INTO presets (
            name,
            category,
            preset_type
        )
        VALUES (?, ?, ?)
    """, presets)

    connection.commit()