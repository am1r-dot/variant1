from flask import render_template, request, redirect, url_for
from board import app, db
from board.models import Ad, Category


@app.route("/")
def index():
    ads = Ad.query.all()
    return render_template("index.html", ads=ads)


@app.route("/ad/<int:id>")
def ad_page(id):
    ad = Ad.query.get_or_404(id)
    return render_template("ad.html", ad=ad)


@app.route("/new", methods=["GET", "POST"])
def new_ad():
    categories = Category.query.all()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        price = request.form["price"]
        category_id = request.form["category"]

        if title.strip() == "" or description.strip() == "":
            return render_template(
                "new.html",
                categories=categories,
                error="Заполните все поля."
            )

        try:
            price = float(price)
            if price < 0:
                raise ValueError
        except ValueError:
            return render_template(
                "new.html",
                categories=categories,
                error="Цена должна быть числом и не может быть отрицательной."
            )

        ad = Ad(
            title=title,
            description=description,
            price=price,
            category_id=category_id
        )

        db.session.add(ad)
        db.session.commit()

        return redirect(url_for("index"))

    return render_template("new.html", categories=categories)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
