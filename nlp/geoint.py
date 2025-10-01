# -*- coding: utf-8 -*-
# Created by Alejandro Molina
# sept 2025
# 
# The code is licensed under the MIT License - see the LICENSE file for details.
# Copyright (c) 2025 Laboratorio Nacional de Geointeligencia
# Secihti - CentroGeo

from app.config import Config
from langdetect import detect
from flair.data import Sentence
from flair.models import SequenceTagger
from lexrank import LexRank
from lexrank.mappings.stopwords import STOPWORDS
import spacy
import numpy as np
import ssl
import certifi
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderUnavailable, GeocoderTimedOut
import time

ctx = ssl.create_default_context(cafile=certifi.where())

geocoded_toponyms = {}
def get_coordinates(geolocator, toponyms):
    topohash = dict()
    for toponym in toponyms:
        location_raw = geocoded_toponyms.get(toponym)
        if location_raw:
            print(f"Retrieved '{toponym}' from cache.")
            #print(geocoded_toponyms[location_raw])
            topohash[toponym] = location_raw
            continue
        # not in cache call remote geocoder
        try:
            location = geolocator.geocode(toponym)
            if location:
                #geocoded_toponyms[toponym] = (location.latitude, location.longitude)
                geocoded_toponyms[toponym] = location.raw
                print(f"Geocoded '{toponym}' on first attemp.")
                print(location.raw)
                topohash[toponym] = location.raw
            else:
                print(f"Could not geocode '{toponym}' on first attemp  ")
        except (GeocoderUnavailable, GeocoderTimedOut) as e:
            print(f"Geocoding error for '{toponym}': {e}. Retrying after a short delay.")
            time.sleep(5)  # Wait for 5 seconds before retrying
            try:
                location = geolocator.geocode(toponym)
                if location:
                    geocoded_toponyms[toponym] = location.raw
                    print(f"Geocoded '{toponym}' on retry ")
                    print(location.raw)
                    topohash[toponym] = location.raw
                else:
                    print(f"Could not geocode '{toponym}' on retry ")
            except Exception as e_retry:
                print(f"Geocoding failed for '{toponym}' after retry: {e_retry} ")
                topohash[toponym] = ''
        except Exception as e:
            print(f"An unexpected error occurred while geocoding '{toponym}': {e} ")
        time.sleep(1) # Add a small delay to avoid overwhelming the geocoding service
    return topohash

def geocentrality(toponyms, centrality_scores):
    geotuples = []
    if len(toponyms) == 0:
        return geotuples, 0.0

    for i, score in enumerate(centrality_scores):
        topos = toponyms[i]
        if len(topos)==0:
            pair = (0.0, [])
        else:
            pair = (score,topos)
        geotuples.append(pair)
    maxtopo = max(geotuples, key=lambda pair: pair[0])
    return geotuples, maxtopo

def get_lrscores(list_sentences, lxr):
    scores_cont = lxr.rank_sentences(
    list_sentences,
    threshold=None,
    fast_power_method=True,)
    lxr_scores = np.array(scores_cont)
    return lxr_scores.tolist()

def lxr_load():
    documents_dir = Config.TINYCOPUS
    documents = []
    for file_path in documents_dir.files('*.txt'):
        with file_path.open(mode='rt', encoding='utf-8') as fp:
            documents.append(fp.readlines())
    lxr = LexRank(documents, stopwords=STOPWORDS['en'].union(STOPWORDS['es']))
    return lxr

def get_NER(s, NERtagger, nertypes=['LOC','PER','ORG','MISC']):
  # predict NER
  sent_obj=Sentence(s)
  NERtagger.predict(sent_obj)
  ents =[]
  for entity in sent_obj.get_spans('ner'):
    if entity.tag in nertypes:
      ents.append(entity.text)
  norep_sorted = list(set(ents))

  return sorted(norep_sorted)

def topolist(raw_sentences, NERtagger):
  topolist = list()
  for s in raw_sentences:
    #print(s)
    t = get_NER(s, NERtagger, nertypes=['LOC'])
    topolist.append(t)
  return (topolist)

def lang_detect(text):
    return detect(text)

def load_en_spicy():
    eng_spacy = spacy.load("en_core_web_sm")
    return eng_spacy

def load_es_spicy():
    esp_spacy = spacy.load("es_core_news_sm")
    return esp_spacy

def split_sentences(text, lang_model):
    doc = lang_model(text)
    sentences = [sent.text for sent in doc.sents]
    return sentences

def load_eng_NERtagger():
    return SequenceTagger.load('flair/ner-english-large')

def load_spa_NERtagger():
    return SequenceTagger.load('flair/ner-spanish-large')

def load_geolocator():
    geolocator = Nominatim(user_agent="geocentrality_app",ssl_context=ctx)
    return geolocator
