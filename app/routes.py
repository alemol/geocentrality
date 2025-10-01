# -*- coding: utf-8 -*-
# Created by Alejandro Molina
# sept 2025
# 
# The code is licensed under the MIT License - see the LICENSE file for details.
# Copyright (c) 2025 Laboratorio Nacional de Geointeligencia
# Secihti - CentroGeo

from flask import Blueprint, request, jsonify
from nlp.geoint import geocentrality, get_coordinates, lang_detect, load_geolocator, load_en_spicy, load_es_spicy, load_eng_NERtagger, load_spa_NERtagger, split_sentences, topolist, lxr_load, get_lrscores

# sent splitters
eng_spacy = load_en_spicy()
esp_spacy = load_es_spicy()
# NER taggers
eng_NERtagger = load_eng_NERtagger()
spa_NERtagger = load_spa_NERtagger()
# Centrality scoring
lxr = lxr_load()
# geocoder
geocoder = load_geolocator()

bp = Blueprint("routes", __name__)

@bp.route("/process", methods=["POST"])
def process():
    """Example endpoint: receives JSON and prints title & abstract."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON payload received"}), 400

    title = data.get("title")
    abstract = data.get("abstract")

    if not title or not abstract:
        return jsonify({"error": "Missing 'title' or 'abstract'"}), 400

    # For now, just print (could be logging later)
    print(f"Title: {title}")
    print(f"Abstract: {abstract}")
    ################
    # Evaluating the language of the text from probabilistic model
    lang_code = lang_detect(abstract)
    ################
    # Splitting sentences depending on the language
    full_text = title+'.\n'+abstract
    if lang_code == 'es':
        sentences = split_sentences(full_text, esp_spacy)
        GNERTagger = spa_NERtagger
    else:
        sentences = split_sentences(full_text, eng_spacy)
        GNERTagger = eng_NERtagger
    ################
    # GNER tagging sentences
    toponyms = topolist(sentences,GNERTagger)
    ################
    # Centrality scoring by lexrank
    centrality_scores = get_lrscores(sentences, lxr)
    print(centrality_scores, type(centrality_scores))
    ################
    # GeoCentrality scoring
    geocentral_scores, (max_score, central_toponyms) = geocentrality(toponyms,centrality_scores)
    ################
    # Toponym resolution by Geocoging API
    places = get_coordinates(geocoder, central_toponyms) if len(central_toponyms) > 1 else list([])
    ################
    # Json formating
    return jsonify({
        "title": title,
        "abstract": abstract,
        "lang": lang_code,
        "sentences": sentences,
        "toponyms": toponyms,
        "centrality" : centrality_scores,
        "geocentrality": geocentral_scores,
        "maxtopocentral": (max_score, central_toponyms),
        "places": places
    })
