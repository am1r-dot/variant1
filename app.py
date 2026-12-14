from board import app, db
from board.models import Category

with app.app_context():
    db.create_all()

    if Category.query.count() == 0:
        categories = ["Техника", "Одежда", "Мебель", "Другое"]
        for name in categories:
            db.session.add(Category(name=name))
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)
