import csv
import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = Path(r"C:\Users\USER\Desktop\AI_ML\Career_prediction\career_dataset_100.csv")

load_dotenv(PROJECT_ROOT / ".env")


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "careerpath_ai"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "root"),
    )


def create_careers_table(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS careers (
            career_id SERIAL PRIMARY KEY,
            career VARCHAR(100) NOT NULL,
            required_skills TEXT NOT NULL,
            image TEXT,
            description TEXT,
            learn_link TEXT,
            salary VARCHAR(50)
        )
    """)


def import_careers():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

    conn = get_connection()
    cur = conn.cursor()

    try:
        create_careers_table(cur)

        with CSV_FILE.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            required_columns = {
                "Career",
                "Required_Skills",
                "Image",
                "Description",
                "Learn_Link",
                "Salary",
            }

            missing = required_columns - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"Missing CSV columns: {', '.join(sorted(missing))}")

            inserted = 0
            for row in reader:
                cur.execute("""
                    INSERT INTO careers
                        (career, required_skills, image, description, learn_link, salary)
                    VALUES
                        (%s, %s, %s, %s, %s, %s)
                """, (
                    row["Career"],
                    row["Required_Skills"],
                    row["Image"],
                    row["Description"],
                    row["Learn_Link"],
                    row["Salary"],
                ))
                inserted += 1

        conn.commit()
        print(f"Data imported successfully. Total careers inserted: {inserted}")

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    import_careers()
