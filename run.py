# -*- coding: utf-8 -*-
# Created by Alejandro Molina
# sept 2025
# 
# The code is licensed under the MIT License - see the LICENSE file for details.
# Copyright (c) 2025 Laboratorio Nacional de Geointeligencia
# Secihti - CentroGeo

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
