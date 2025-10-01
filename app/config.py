# -*- coding: utf-8 -*-
# Created by Alejandro Molina
# sept 2025
# 
# The code is licensed under the MIT License - see the LICENSE file for details.
# Copyright (c) 2025 Laboratorio Nacional de Geointeligencia
# Secihti - CentroGeo

import os
import re
from os.path import (join, exists, dirname, abspath)
from path import Path

class Config:
    """Base configuration for Geocentrality App."""
    DEBUG = True
    TESTING = False    
    PROJECT_ROOT = str(Path(dirname(abspath(__file__))))
    TINYCOPUS = Path("assets/tinycorpus")
