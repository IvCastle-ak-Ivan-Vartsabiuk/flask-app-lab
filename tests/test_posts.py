from flask import request, flash, redirect, url_for, render_template
from app import app, db
from app.products.models import Post

@app.route("/post/create", methods=["GET", "POST"])
def create_post():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")  # має збігатися з моделлю Post

        if not title or not content:
            flash("Помилка: title або content відсутні", "danger")
            return redirect(url_for("create_post"))

        post = Post(title=title, content=content)
        db.session.add(post)
        db.session.commit()

        flash("Пост створено!", "success")
        return redirect(url_for("list_posts"))

    return """
    <form method="POST">
        <label>Title: <input type="text" name="title"></label><br>
        <label>Content: <textarea name="content"></textarea></label><br>
        <button type="submit">Create Post</button>
    </form>
    """
