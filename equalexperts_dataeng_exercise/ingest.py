import duckdb
import os
from equalexperts_dataeng_exercise.config import DB_PATH

def main():
    file_path = os.path.join("uncommitted", "votes.jsonl")
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Missing file: {file_path}")

    con = duckdb.connect(str(DB_PATH))

    con.execute("CREATE SCHEMA IF NOT EXISTS blog_analysis;")

    con.execute("""
        CREATE TABLE IF NOT EXISTS blog_analysis.votes (
            Id INTEGER PRIMARY KEY,
            PostId INTEGER,
            VoteTypeId INTEGER,
            CreationDate TIMESTAMP
        );
    """)

    # Load and insert data
    con.execute(f"""
        INSERT INTO blog_analysis.votes
        SELECT Id::INTEGER, PostId::INTEGER, VoteTypeId::INTEGER, CreationDate::TIMESTAMP
        FROM read_json_auto('{file_path}', format='newline_delimited')
        ON CONFLICT (Id) DO NOTHING;
    """)

    print("Ingestion complete.")  # ✅ no emoji

if __name__ == "__main__":
    main()
