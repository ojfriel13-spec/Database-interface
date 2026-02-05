from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    comment = db.Column(db.String(500), nullable=False)
    comment_type = db.Column(db.String(100))
    severity = db.Column(db.String(50))
    category = db.Column(db.String(100))
    example_fix = db.Column(db.String(500))
    source_table = db.Column(db.String(50))

    def to_dict(self):
        return {
            "id": self.id,
            "comment": self.comment,
            "comment_type": self.comment_type,
            "severity": self.severity,
            "category": self.category,
            "example_fix": self.example_fix,
            "source_table": self.source_table,
        }
