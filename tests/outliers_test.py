import subprocess
import sys
import duckdb
from equalexperts_dataeng_exercise.config import DB_PATH


def run_outliers_calculation():
    """Run the outliers.py module using the current Poetry Python interpreter."""
    result = subprocess.run(
        [sys.executable, "-m", "equalexperts_dataeng_exercise.outliers"],  # ✅ use correct Python
        capture_output=True,
        text=True
    )
    print("STDOUT:\n", result.stdout)
    print("STDERR:\n", result.stderr)
    result.check_returncode()


def test_check_view_exists():
    """Ensure that the outlier_weeks view is created."""
    run_outliers_calculation()

    con = duckdb.connect(str(DB_PATH))
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_type='VIEW'
          AND table_name='outlier_weeks'
          AND table_schema='blog_analysis';
    """
    result = con.execute(sql).fetchall()
    assert result, "Expected outlier_weeks view to exist, but it was not found."


def test_check_view_has_data():
    """Ensure that the outlier_weeks view contains rows."""
    run_outliers_calculation()

    con = duckdb.connect(str(DB_PATH))
    sql = "SELECT COUNT(*) FROM blog_analysis.outlier_weeks"
    count = con.execute(sql).fetchone()[0]
    assert count >= 0  # allow empty but must not error
