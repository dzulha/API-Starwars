from flask import Flask, jsonify, request
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

from src.models import db, User, Planet, Character, Post, Comment, FavoritePlanet, FavoriteCharacter

load_dotenv()

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///starwars.db")
    if app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgres://"):
        app.config["SQLALCHEMY_DATABASE_URI"] = app.config["SQLALCHEMY_DATABASE_URI"].replace("postgres://", "postgresql://", 1)
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "change-me")

    db.init_app(app)
    Migrate(app, db)
    CORS(app, resources={r"/*": {"origins": "*"}})
    JWTManager(app)

    def current_user_id() -> int:
        uid = request.headers.get("X-User-Id")
        try:
            return int(uid) if uid is not None else 1
        except ValueError:
            return 1

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.get("/")
    def root():
        return jsonify({"message": "StarWars API up"}), 200

    @app.get("/people")
    def list_people():
        people = Character.query.order_by(Character.id.asc()).all()
        return jsonify([p.serialize() for p in people]), 200

    @app.get("/people/<int:people_id>")
    def get_people(people_id: int):
        p = Character.query.get_or_404(people_id)
        return jsonify(p.serialize()), 200

    @app.get("/planets")
    def list_planets():
        planets = Planet.query.order_by(Planet.id.asc()).all()
        return jsonify([pl.serialize() for pl in planets]), 200

    @app.get("/planets/<int:planet_id>")
    def get_planet(planet_id: int):
        pl = Planet.query.get_or_404(planet_id)
        return jsonify(pl.serialize()), 200

    @app.get("/users")
    def list_users():
        users = User.query.order_by(User.id.asc()).all()
        return jsonify([u.serialize() for u in users]), 200

    @app.get("/users/favorites")
    def list_my_favorites():
        uid = current_user_id()
        user = User.query.get_or_404(uid)
        fav_planets = [fp.planet.serialize() for fp in user.favorite_planets]
        fav_people = [fc.character.serialize() for fc in user.favorite_characters]
        return jsonify({"user_id": uid, "planets": fav_planets, "people": fav_people}), 200

    @app.post("/favorite/planet/<int:planet_id>")
    def add_fav_planet(planet_id: int):
        uid = current_user_id()
        user = User.query.get_or_404(uid)
        planet = Planet.query.get_or_404(planet_id)
        exists = FavoritePlanet.query.filter_by(user_id=user.id, planet_id=planet.id).first()
        if exists:
            return jsonify({"msg": "Planet already in favorites"}), 200
        fav = FavoritePlanet(user_id=user.id, planet_id=planet.id)
        db.session.add(fav)
        db.session.commit()
        return jsonify({"msg": "Planet added to favorites", "favorite_id": fav.id}), 201

    @app.post("/favorite/people/<int:people_id>")
    def add_fav_people(people_id: int):
        uid = current_user_id()
        user = User.query.get_or_404(uid)
        person = Character.query.get_or_404(people_id)
        exists = FavoriteCharacter.query.filter_by(user_id=user.id, character_id=person.id).first()
        if exists:
            return jsonify({"msg": "Character already in favorites"}), 200
        fav = FavoriteCharacter(user_id=user.id, character_id=person.id)
        db.session.add(fav)
        db.session.commit()
        return jsonify({"msg": "Character added to favorites", "favorite_id": fav.id}), 201

    @app.delete("/favorite/planet/<int:planet_id>")
    def delete_fav_planet(planet_id: int):
        uid = current_user_id()
        fav = FavoritePlanet.query.filter_by(user_id=uid, planet_id=planet_id).first()
        if not fav:
            return jsonify({"msg": "Favorite planet not found"}), 404
        db.session.delete(fav)
        db.session.commit()
        return jsonify({"msg": "Favorite planet removed"}), 200

    @app.delete("/favorite/people/<int:people_id>")
    def delete_fav_people(people_id: int):
        uid = current_user_id()
        fav = FavoriteCharacter.query.filter_by(user_id=uid, character_id=people_id).first()
        if not fav:
            return jsonify({"msg": "Favorite character not found"}), 404
        db.session.delete(fav)
        db.session.commit()
        return jsonify({"msg": "Favorite character removed"}), 200

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "Bad request"}), 400

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Internal server error"}), 500

    @app.cli.command("seed")
    def seed():
        if not User.query.first():
            db.session.add(User(username="luke", email="luke@rebels.org", password="secret"))
        if not Planet.query.first():
            db.session.add_all([
                Planet(name="Tatooine", climate="arid", terrain="desert", population=200000),
                Planet(name="Hoth", climate="frozen", terrain="tundra", population=0),
            ])
        if not Character.query.first():
            db.session.add_all([
                Character(name="Luke Skywalker", gender="male", birth_year="19BBY"),
                Character(name="Leia Organa", gender="female", birth_year="19BBY"),
            ])
        db.session.commit()
        print("Seed OK")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
