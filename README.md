# YouTube Trends

Exploratory data analysis of the 5,000 most-viewed YouTube videos, built in Python with NumPy and Matplotlib.

![Number of videos per category](docs/img/categorias_cantidad.png)

## Features

An interactive console menu lets you explore the dataset:

1. **General information** — total videos, unique channels and categories
2. **Most-viewed video** — title, channel and view count
3. **Top 10 videos** by views
4. **Category analysis** — number of videos and total views per category
5. **Top 10 channels** with the most videos in the ranking
6. **Likes vs. views** — averages, Pearson correlation, outlier filtering (IQR) and linear regression
7. **Videos per year** of publication
8. **Charts** — six Matplotlib visualizations of the analyses above

## Key findings

From the included dataset (`youtube_top5000_metrics.csv`):

- 5,000 videos from 486 channels across 14 categories.
- Music is by far the largest category, followed by Entertainment and Education.
- The correlation between likes and views is **r = 0.58** using all 4,881 videos with like data,
  and drops to **r = 0.39** after removing 411 outliers — the strong overall correlation is driven
  largely by a handful of extremely popular videos.

| Likes vs. views | Without outliers |
|---|---|
| ![Likes vs views](docs/img/likes_vistas.png) | ![Likes vs views without outliers](docs/img/likes_vistas_sin_atipicos.png) |

## Tech stack

- **Python** — data loading with the standard `csv` module
- **NumPy** — percentiles, correlation and linear regression
- **Matplotlib** — bar, line and scatter charts

## Dataset

`youtube_top5000_metrics.csv` contains 32 columns per video, including views, likes, comments,
category, channel data, publication date and duration.

Source: [Mendeley Data](https://data.mendeley.com/datasets/btywb3jt8w)

## Run it locally

Requires Python 3.

```bash
git clone https://github.com/condomarisabel-glitch/Youtube-Trends.git
cd Youtube-Trends
pip install -r requirements.txt
python Youtube_Trends.py
```

Then choose an option from the menu (1–9).

## What I learned

How to turn raw engagement data such as likes and views into analyzable patterns, using correlation, outlier filtering and charts to find what really drives a video's popularity.

---

## Resumen en español

Análisis exploratorio de los 5000 videos más vistos de YouTube con Python, NumPy y Matplotlib.
Desde un menú en consola se pueden ver los videos y canales más populares, el análisis por
categoría y por año, y la relación entre likes y visualizaciones (correlación, filtrado de valores
atípicos con IQR y regresión lineal), además de seis gráficos.

Datos: [Mendeley Data](https://data.mendeley.com/datasets/btywb3jt8w).
Aprendí cómo transformar datos de interacción, como likes y visualizaciones, en patrones analizables, usando correlación, filtrado de valores atípicos y gráficos para entender qué influye en la popularidad de un video.
