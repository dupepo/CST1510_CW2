````
# <QUAKEtracker>

<QUAKEtracker is an earthquake monitoring dashboard that displays recorded earthquake events. It allows users to view each earthquake's magnitude, location, time and type.>

**Data:** <Earthquake records are collected from the USGS Earthquake API. (https://earthquake.usgs.gov/fdsnws/event/1/query)>

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |