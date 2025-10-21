import duckdb
from equalexperts_dataeng_exercise.config import DB_PATH

def main():
    # Connect to the DuckDB database
    con = duckdb.connect(str(DB_PATH))

    # Ensure the schema exists
    con.execute("CREATE SCHEMA IF NOT EXISTS blog_analysis;")

    # Create or replace the view for weekly outliers
    con.execute("""
        CREATE OR REPLACE VIEW blog_analysis.outlier_weeks AS
        WITH vote_counts AS (
            SELECT
                DATE_TRUNC('week', CreationDate) AS week,
                COUNT(*) AS vote_count
            FROM blog_analysis.votes
            GROUP BY week
        ),
        stats AS (
            SELECT
                AVG(vote_count) AS mean,
                STDDEV_SAMP(vote_count) AS stddev
            FROM vote_counts
        )
        SELECT
            v.week,
            v.vote_count
        FROM vote_counts v, stats s
        WHERE v.vote_count > s.mean + 2 * s.stddev
        ORDER BY v.week;
    """)

    print("Outlier view created.")

if __name__ == "__main__":
    main()
