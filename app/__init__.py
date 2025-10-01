# -*- coding: utf-8 -*-
# Created by Alejandro Molina
# sept 2025
# 
# The code is licensed under the MIT License - see the LICENSE file for details.
# Copyright (c) 2025 Laboratorio Nacional de Geointeligencia
# Secihti - CentroGeo

from flask import Flask

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)

    # Load config
    app.config.from_object("app.config.Config")

    # Register routes
    from app.routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    return app
