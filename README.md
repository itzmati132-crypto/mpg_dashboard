# 🚗 MPG Cars Dashboard

A sleek, dark-themed auto performance analytics dashboard built with Streamlit.

## Setup

1. Place `mpg.csv` inside the `data/` folder.

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

## Features

- **Dark racing theme** with Bebas Neue typography
- **10 interactive charts**: Histogram, Line, Scatter (x2), Bar (x3), Pie, Heatmap, Stacked Bar
- **Smart sidebar filters**: Origin, Cylinders, Model Year, MPG Range
- **Live KPI cards**: Total Cars, Avg MPG, Avg HP, Avg Weight
- **Color-coded by origin**: USA 🔵, Europe 🟢, Japan 🟡

## Data Format (mpg.csv)

Expected columns: `mpg, cylinders, displacement, horsepower, weight, acceleration, model_year, origin, car name`

Download from: https://archive.ics.uci.edu/ml/datasets/auto+mpg
