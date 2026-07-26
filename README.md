# 🎬 CineStats — IMDb Movie Ratings Dashboard

A professional interactive movie ratings analytics dashboard built with Python Dash and Plotly.

---

## 📁 Project Structure

```
movie_ratings/
├── dashboard.py        ← Main dashboard app
├── clean.py            ← Data cleaning script
├── graphs.py           ← Static graph generator
├── imdb_clean.csv      ← Cleaned dataset
├── imdb_top_1000.csv   ← Original dataset
└── README.md           ← This file
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.x | Core programming language |
| Pandas | Data loading and manipulation |
| NumPy | Statistical calculations |
| Plotly | Interactive charts |
| Dash | Web dashboard framework |
| Matplotlib | Static graph generation |
| Seaborn | Static graph styling |

---

## 📦 Installation

**Step 1 — Install required libraries:**

```bash
pip install dash plotly pandas numpy matplotlib seaborn
```

**Step 2 — Place dataset in project folder:**

```
imdb_top_1000.csv  ← from Kaggle
```

Dataset link:
```
https://www.kaggle.com/datasets/harshitshankhdhar/imdb-dataset-of-top-1000-movies-and-tv-shows
```

---

## 🚀 How to Run

**Step 1 — Clean the dataset:**

```bash
python clean.py
```

This creates `imdb_clean.csv`

**Step 2 — Run the dashboard:**

```bash
python dashboard.py
```

**Step 3 — Open browser:**

```
http://127.0.0.1:8053
```

---

## ✅ Project Steps Completed

### Step 1 — Import Libraries
- pandas, numpy, matplotlib, seaborn, plotly, dash

### Step 2 — Load Dataset
- Loaded IMDb Top 1000 Movies CSV
- Displayed shape, columns, info, describe

### Step 3 — Data Cleaning
- Checked and removed null values
- Removed duplicate rows
- Fixed data types (Year → int, Votes → int, Gross → float)
- Renamed columns for clarity

### Step 4 — Exploratory Data Analysis (EDA)
- Average rating: **7.95**
- Median rating: **7.90**
- Mode rating: **7.80**
- Highest rated: **The Shawshank Redemption (9.3)**
- Lowest rated identified
- Top 10 highest rated movies listed
- Most common genres analyzed
- Movies by year counted

### Step 5 — Data Visualization
- ✅ Histogram of movie ratings (with Mean/Median/Mode lines)
- ✅ Box plot for ratings
- ✅ Bar chart for top genres
- ✅ Line chart of movies per year
- ✅ Scatter plot — Votes vs Rating

### Step 6 — Advanced Analysis
- ✅ Genre-wise average ratings
- ✅ Year-wise rating trends
- ✅ Most voted movies
- ✅ Correlation between votes and ratings
- ✅ Statistical summary (Mean, Median, Mode, Std Dev, Min, Max)

### Step 7 — Dashboard
- ✅ Interactive Dash dashboard
- ✅ Black & Gold professional theme
- ✅ Left sidebar navigation
- ✅ Trending #1 movie hero section
- ✅ Search bar
- ✅ Filters (Genre, Language, Year Range, Min Rating)
- ✅ Filter reflect pills
- ✅ Movie poster carousel with click-to-view details
- ✅ Statistics box (Mean/Median/Mode auto-update)
- ✅ Interactive sortable/filterable data table

---

## 📊 Dashboard Features

### 🖥️ Left Sidebar Navigation
- Click nav items to scroll to sections
- Overview, Filters, Top Rated, Charts, Statistics, Data Table

### 🎬 Trending Section
- Shows #1 top rated movie with poster, rating, genre, overview

### 🔍 Search Bar
- Search by movie name, genre, or director

### 🎛️ Filters
- **Genre** — filter by drama, action, comedy etc.
- **Language** — filter by language
- **Year Range** — slider to select year range
- **Min Rating** — slider to set minimum rating
- Filter reflect pills show active filters

### 📦 Statistics Box
| Statistic | Description |
|-----------|-------------|
| Mean | Average rating of filtered movies |
| Median | Middle value of ratings |
| Mode | Most frequent rating |
| Std Dev | Spread of ratings |
| Min | Lowest rating |
| Max | Highest rating |
| Count | Total movies in filter |

### 🎠 Movie Carousel
- Shows top 5 rated movies per page
- Prev/Next navigation
- Click poster → full movie details (title, rating, genre, director, cast, year, votes, overview)

### 📋 Interactive Data Table
- Sort any column (click header)
- Filter each column individually
- 10 movies per page with pagination

---

## 📈 Key Insights

1. **Most movies** cluster between ratings **6.5 to 8.0**
2. **Drama** is the most common genre with highest movie count
3. **Biography** and **Crime** genres have the highest average ratings
4. Movie production increased sharply **post-1990**
5. **Positive correlation** exists between votes and rating (r ≈ 0.62)
6. Mean ≈ Median ≈ Mode → distribution is approximately **normal / slightly left-skewed**

---

## 🎤 Interview Questions & Answers

**1. What is Exploratory Data Analysis (EDA)?**
EDA is the process of analyzing datasets to summarize their main characteristics using statistical methods and visualizations before applying machine learning models.

**2. Why is data cleaning important?**
Raw data contains missing values, duplicates, and incorrect data types that can lead to wrong analysis. Cleaning ensures data quality and accuracy.

**3. What is the use of a histogram?**
A histogram shows the distribution of a numerical variable — how frequently values fall into ranges (bins). It helps identify skewness, outliers, and central tendency.

**4. What is a boxplot used for?**
A boxplot visualizes the spread of data — showing Q1, median, Q3, and outliers. It helps compare distributions across groups.

**5. Which libraries were used and why?**
- **Pandas** — data loading, cleaning, manipulation
- **NumPy** — numerical calculations
- **Matplotlib/Seaborn** — static visualizations
- **Plotly/Dash** — interactive web dashboard

**6. What challenges did you face?**
- Handling missing values in Gross and Meta_score columns
- Converting data types (Year stored as string, Votes with commas)
- Making the dashboard responsive across different screen sizes

**7. What insights did you gain?**
- Drama is the dominant genre but Biography has higher average ratings
- Higher vote count generally correlates with higher ratings
- Most top-rated movies are from the 1990s–2000s

---

## 🏁 Conclusion

This project successfully analyzed the IMDb Top 1000 Movies dataset using Python. It demonstrates complete data science workflow from data cleaning to interactive visualization. The dashboard provides real-time filtering and statistical analysis making it a practical data analytics tool.

---

*Built for HEX Softwares Training Project — Python Data Analysis*
