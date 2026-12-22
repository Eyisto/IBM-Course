# Falcon 9 first-stage landing analysis

This IBM Applied Data Science Capstone explores how mission characteristics relate to first-stage landing outcomes. The course definition counts controlled ocean landings as successes. A positive prediction therefore does not guarantee a reusable booster.

## Results

Of 90 flights, 60 met the course definition of success. A depth-two decision tree classified 15 of 18 test flights correctly, compared with 14 for each of the other three models. The SVM led in cross-validation. The one-flight difference on the test set warrants caution.

## Project files

| Stage | Notebook or script |
| --- | --- |
| Collection and preparation | [Web scraping](jupyter-labs-webscraping.ipynb), [Data wrangling](labs-jupyter-spacex-Data%20wrangling.ipynb) |
| Exploratory analysis | [Visualization](edadataviz.ipynb), [SQLite](jupyter-labs-eda-sql-coursera_sqllite.ipynb) |
| Interactive analysis | [Folium](lab_jupyter_launch_site_location.ipynb), [Dash](Dashboard_with_Plotly_Dash.ipynb), [Local explorer](explorer.py) |
| Prediction | [Executed classification notebook](Falcon9_Classification.ipynb), [SQL and model comparison](analysis.py) |
| Figures | [Chart generation](plots.py) |

## Reproduce the report

Run these commands from the repository root with Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analysis.py
python plots.py
python explorer.py
```

Open [Dash](http://127.0.0.1:8064/) or the Folium views for [US sites](http://127.0.0.1:8064/map/0), [Florida](http://127.0.0.1:8064/map/1) and [the coastline](http://127.0.0.1:8064/map/2). Maps require internet access. The original dashboard notebook uses port 8051. Some original lab notebooks use the IBM hosted environment.

## Data

IBM Skills Network, DS0321EN. The course uses distinct samples. Compare rates within each sample.

- dataset_part_2.csv and dataset_part_3.csv contain 90 flights and their encoded features in matching flight order.
- Spacex.csv contains 101 SQL records with a launch site.
- spacex_launch_geo.csv and spacex_launch_dash.csv cover 56 launches. The original Dash notebook uses the latter file for booster categories.

The stock data notebook belongs to a separate course exercise.
