# geocentrality

geocentrality is a novel framework to analyze textual information by automatically detecting not only territorial mentions or toponyms in documents, but also identifying when those geographic references are central to the document’s theme rather than merely tangential.

This project combines techniques from Natural Language Processing (NLP) and Geographic Information Systems (GIS), including: Named Entity Recognition (NER), Geocoding, Toponym Resolution, and Centrality Algorithms.

The software supports English and Spanish processing and outputs geographic coordinates of central toponyms.


![map](assets/mapcentrality.png)


## Requirements

Python 3.11.6 and additional dependencies listed in `requirements.txt`

`pip install -r requirements.txt`

## Usage

Start the service

`python run.py`

In a local environment (server), send the request via HTTP to port 5000 [http://localhost:5000](http://localhost:5000). In production, you'll need to configure the host and the necessary ports.

## POST request with JSON input:

Las peticiones deben hacerse con HTTP POST usando el header "Content-Type: application/json" mediante un JSON codificado en UTF-8 con campo **"texto"** conteniendo la descripción de la solicitud. Por ejemplo:

``` 
curl -X POST http://127.0.0.1:5000/process      -H "Content-Type: application/json"      -d '{"title": "Comparative Analysis of Water Quality Applying Statistic and Machine Learning Method: A Case Study in Coyuca Lagoon and Tecpan River, Mexico", "abstract": "The water quality monitoring of lotic and lentic ecosystems allows for informing the possible use in human activities and the consumption of the vital liquid. This work measures the biochemical parameters in Coyuca Lagoon and Tecpan River, localized in Guerrero, Mexico. A comparative statistical analysis of six physicochemical factors in lentic and lotic ecosystems was carried out, finding individual pH values slightly higher for the lagoon ecosystem and lower for the river. For electrical conductivity, we find river sites with parameters lower than 500 μS/cm ideal for human use and consumption. On the contrary, in sites of the lagoon system, the conductivity was higher. As for the total hardness of the river, the values are within the Mexican standard; however, for the lagoon ecosystem, the water has a higher amount of calcium and magnesium salts and is not recommended for human consumption. For chlorides, the lagoon system exceeds the limits of regulations for human consumption; otherwise, it happens with the lotic system. The values of total alkalinity and total dissolved solids are higher for the lentic system than for the lotic one. Finally, the machine learning method shows the importance of measuring other parameters to determine the water quality, especially the salinity and calcium hardness."}'
```


## Service response

The service will return:

La clasificación de reportes de atención ciudadana para la ciudad de México está basada en _deep learning_, por ello en la respuesta se presentan valores numéricos correspondientes al score de **"confianza"** que se puede tener en la asociación entre una solicitud y un motivo asociado de manera automática. El score de confianza es un número real en el intervalo `[0.0, 1.0]` tal que los valores bajos (cercanos a cero) corresponden a baja confianza mientras que los valores altos (cercanos a uno), corresponden a alta confianza. Por ejemplo:


```
{
  "abstract": "The water quality monitoring of lotic and lentic ecosystems allows for informing the possible use in human activities and the consumption of the vital liquid. This work measures the biochemical parameters in Coyuca Lagoon and Tecpan River, localized in Guerrero, Mexico. A comparative statistical analysis of six physicochemical factors in lentic and lotic ecosystems was carried out, finding individual pH values slightly higher for the lagoon ecosystem and lower for the river. For electrical conductivity, we find river sites with parameters lower than 500 \u03bcS/cm ideal for human use and consumption. On the contrary, in sites of the lagoon system, the conductivity was higher. As for the total hardness of the river, the values are within the Mexican standard; however, for the lagoon ecosystem, the water has a higher amount of calcium and magnesium salts and is not recommended for human consumption. For chlorides, the lagoon system exceeds the limits of regulations for human consumption; otherwise, it happens with the lotic system. The values of total alkalinity and total dissolved solids are higher for the lentic system than for the lotic one. Finally, the machine learning method shows the importance of measuring other parameters to determine the water quality, especially the salinity and calcium hardness.",
  "centrality": [
    1.0620334799126498,
    0.9715990841049941,
    0.8983451578366728,
    1.0849738825076363,
    0.9447056607661167,
    1.0308305595633924,
    1.2297256690439007,
    1.0679473456447255,
    0.931739435405337,
    0.77809972521456
  ],
  "geocentrality": [
    [
      1.0620334799126498,
      [
        "Coyuca Lagoon",
        "Mexico",
        "Tecpan River"
      ]
    ],
    [
      0.0,
      []
    ],
    [
      0.8983451578366728,
      [
        "Coyuca Lagoon",
        "Guerrero",
        "Mexico",
        "Tecpan River"
      ]
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ],
    [
      0.0,
      []
    ]
  ],
  "lang": "en",
  "maxtopocentral": [
    1.0620334799126498,
    [
      "Coyuca Lagoon",
      "Mexico",
      "Tecpan River"
    ]
  ],
  "places": {
    "Mexico": {
      "addresstype": "country",
      "boundingbox": [
        "14.3811832",
        "32.7187133",
        "-118.5991880",
        "-86.4932660"
      ],
      "class": "boundary",
      "display_name": "M\u00e9xico",
      "importance": 0.8847268238074084,
      "lat": "23.6585116",
      "licence": "Data \u00a9 OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright",
      "lon": "-102.0077097",
      "name": "M\u00e9xico",
      "osm_id": 114686,
      "osm_type": "relation",
      "place_id": 291474750,
      "place_rank": 4,
      "type": "administrative"
    }
  },
  "sentences": [
    "Comparative Analysis of Water Quality Applying Statistic and Machine Learning Method: A Case Study in Coyuca Lagoon and Tecpan River, Mexico.\n",
    "The water quality monitoring of lotic and lentic ecosystems allows for informing the possible use in human activities and the consumption of the vital liquid.",
    "This work measures the biochemical parameters in Coyuca Lagoon and Tecpan River, localized in Guerrero, Mexico.",
    "A comparative statistical analysis of six physicochemical factors in lentic and lotic ecosystems was carried out, finding individual pH values slightly higher for the lagoon ecosystem and lower for the river.",
    "For electrical conductivity, we find river sites with parameters lower than 500 \u03bcS/cm ideal for human use and consumption.",
    "On the contrary, in sites of the lagoon system, the conductivity was higher.",
    "As for the total hardness of the river, the values are within the Mexican standard; however, for the lagoon ecosystem, the water has a higher amount of calcium and magnesium salts and is not recommended for human consumption.",
    "For chlorides, the lagoon system exceeds the limits of regulations for human consumption; otherwise, it happens with the lotic system.",
    "The values of total alkalinity and total dissolved solids are higher for the lentic system than for the lotic one.",
    "Finally, the machine learning method shows the importance of measuring other parameters to determine the water quality, especially the salinity and calcium hardness."
  ],
  "title": "Comparative Analysis of Water Quality Applying Statistic and Machine Learning Method: A Case Study in Coyuca Lagoon and Tecpan River, Mexico",
  "toponyms": [
    [
      "Coyuca Lagoon",
      "Mexico",
      "Tecpan River"
    ],
    [],
    [
      "Coyuca Lagoon",
      "Guerrero",
      "Mexico",
      "Tecpan River"
    ],
    [],
    [],
    [],
    [],
    [],
    [],
    []
  ]
}

```




## Author

**Alejandro Molina-Villegas**

* [dblp](https://dblp.uni-trier.de/pers/hd/m/Molina=Villegas:Alejandro)
* [orcid](https://orcid.org/0000-0001-9398-8844)
* [CONACyT-CentroGeo](https://www.centrogeo.org.mx/areas-profile/amolina#investigacion)


## LICENSE


This software is protected under the provisions of Article 168 of the Mexican Federal Copyright Law, within the branch of computer programs. According to this article, software enjoys the same protection granted to other intellectual creations, regardless of the medium in which it is fixed.

The author is Dr. Alejandro Molina affiliated with the National Laboratory of Geointelligence (SECIHTI) – CentroGeo and copyright holder is Centro de Investigación en Ciencias de Información Geoespacial (CentroGeo).

Any reproduction, distribution, public communication, or other form of exploitation of this software, in whole or in part, is prohibited without the prior and express written authorization of the author.
