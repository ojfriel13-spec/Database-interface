from flask import Flask, request, jsonify, render_template, redirect, url_for, flash
from models import db, Comment
import config

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = config.SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = config.SQLALCHEMY_TRACK_MODIFICATIONS
app.config["SECRET_KEY"] = config.SECRET_KEY

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/api/comments", methods=["GET"])
def api_get_comments():
    query = Comment.query
    comment_type = request.args.get("type")
    phrase = request.args.get("phrase")

    if comment_type:
        query = query.filter(Comment.comment_type == comment_type)
    if phrase:
        query = query.filter(Comment.comment.ilike(f"%{phrase}%"))

    comments = query.all()
    data = [c.to_dict() for c in comments]
    return jsonify({"message": "ok", "rows": len(data), "data": data}), 200

@app.route("/api/comments", methods=["POST"])
def api_create_comment():
    data = request.get_json() or {}
    text = data.get("comment")
    if not text:
        return jsonify({"message": "comment is required"}), 400

    c = Comment(
        comment=text,
        comment_type=data.get("comment_type", ""),
        severity=data.get("severity", ""),
        category=data.get("category", ""),
        example_fix=data.get("example_fix", ""),
        source_table=data.get("source_table", ""),
    )
    db.session.add(c)
    db.session.commit()
    return jsonify({"message": "created", "data": c.to_dict()}), 201

@app.route("/api/comments/<int:comment_id>", methods=["PUT"])
def api_update_comment(comment_id):
    c = Comment.query.get_or_404(comment_id)
    data = request.get_json() or {}

    if "comment" in data:
        c.comment = data["comment"]
    if "comment_type" in data:
        c.comment_type = data["comment_type"]
    if "severity" in data:
        c.severity = data["severity"]
    if "category" in data:
        c.category = data["category"]
    if "example_fix" in data:
        c.example_fix = data["example_fix"]
    if "source_table" in data:
        c.source_table = data["source_table"]

    db.session.commit()
    return jsonify({"message": "updated", "data": c.to_dict()}), 200

@app.route("/api/comments/<int:comment_id>", methods=["DELETE"])
def api_delete_comment(comment_id):
    c = Comment.query.get_or_404(comment_id)
    db.session.delete(c)
    db.session.commit()
    return jsonify({"message": "deleted"}), 200

@app.route("/")
def index():
    t = request.args.get("type")
    query = Comment.query
    if t:
        query = query.filter(Comment.comment_type == t)
    comments = query.order_by(Comment.id.asc()).all()
    return render_template("index.html", comments=comments)

@app.route("/add", methods=["GET", "POST"])
def add_comment():
    if request.method == "POST":
        text = request.form.get("comment")
        if not text:
            flash("Comment is required")
            return redirect(url_for("add_comment"))

        c = Comment(
            comment=text,
            comment_type=request.form.get("comment_type", ""),
            severity=request.form.get("severity", ""),
            category=request.form.get("category", ""),
            example_fix=request.form.get("example_fix", ""),
            source_table=request.form.get("source_table", ""),
        )
        db.session.add(c)
        db.session.commit()
        flash("Comment added")
        return redirect(url_for("index"))

    return render_template("form.html", comment=None)

@app.route("/edit/<int:comment_id>", methods=["GET", "POST"])
def edit_comment(comment_id):
    c = Comment.query.get_or_404(comment_id)
    if request.method == "POST":
        c.comment = request.form.get("comment", c.comment)
        c.comment_type = request.form.get("comment_type", c.comment_type)
        c.severity = request.form.get("severity", c.severity)
        c.category = request.form.get("category", c.category)
        c.example_fix = request.form.get("example_fix", c.example_fix)
        c.source_table = request.form.get("source_table", c.source_table)
        db.session.commit()
        flash("Comment updated")
        return redirect(url_for("index"))

    return render_template("form.html", comment=c)

@app.route("/delete/<int:comment_id>")
def delete_comment(comment_id):
    c = Comment.query.get_or_404(comment_id)
    db.session.delete(c)
    db.session.commit()
    flash("Comment deleted")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)

