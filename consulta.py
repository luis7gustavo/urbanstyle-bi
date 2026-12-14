"""Reproduz o contraste de rankings para a amostra transcrita."""
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def executar():
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE campanhas (
                id_campanha INTEGER PRIMARY KEY,
                canal TEXT NOT NULL, categoria TEXT NOT NULL, objetivo TEXT NOT NULL,
                receita_liquida_mi INTEGER NOT NULL, lucro_total_mi INTEGER NOT NULL
            )
        """)
        with (ROOT / "data/campanhas_amostra.csv").open(encoding="utf-8", newline="") as arquivo:
            conn.executemany("""
                INSERT INTO campanhas VALUES (:id_campanha, :canal, :categoria,
                    :objetivo, :receita_liquida_mi, :lucro_total_mi)
            """, csv.DictReader(arquivo))
        query = (ROOT / "sql/ranking.sql").read_text(encoding="utf-8")
        return [dict(row) for row in conn.execute(query)]


if __name__ == "__main__":
    for row in executar():
        print(f"{row['categoria']:<18} receita: {row['rank_receita']} | lucro: {row['rank_lucro']}")
