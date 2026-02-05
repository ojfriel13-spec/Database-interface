import pandas as pd
from app import app, db
from models import Comment

def import_csv(file_path, table_name):
    df = pd.read_csv(file_path)
    for _, row in df.iterrows():
        c = Comment(
            comment=row.get("comment", ""),
            comment_type=row.get("comment_type", ""),
            severity=row.get("severity", ""),
            category=row.get("category", ""),
            example_fix=row.get("example_fix", ""),
            source_table=table_name,
        )
        db.session.add(c)
    db.session.commit()
    print("imported", len(df), "rows from", file_path)

if __name__ == "__main__":
    with app.app_context():
        db.drop_all()
        db.create_all()
        import_csv("data/results.csv", "results")
        import_csv("data/conclusions.csv", "conclusions")
        print("done")

