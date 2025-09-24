from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # from app.controllers.main_controller import main
    # app.register_blueprint(main)

    # from app.routes.youtube_routes import youtube_bp
    # app.register_blueprint(youtube_bp, url_prefix='/youtube')
    from app.routes.main_routes import main_bp
    from app.routes.search_router import search_bp
    from app.routes.player_router import player_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(player_bp)

    return app
