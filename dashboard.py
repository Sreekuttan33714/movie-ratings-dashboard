import dash
from dash import dcc, html, Input, Output, dash_table
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import json
import webbrowser
from threading import Timer

df = pd.read_csv('imdb_clean.csv')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

genre_df = df['Genre'].str.split(',').explode().str.strip()
all_genres = ['All'] + sorted(genre_df.unique().tolist())
top1 = df.nlargest(1, 'Rating').iloc[0]
LANGS = ['All Languages', 'English', 'Hindi', 'French', 'Spanish', 'German', 'Italian', 'Japanese']

BG = '#0A0A0A'
SIDEBAR = '#000000'
CARD = '#1A1500'
GOLD = '#FFD700'
GOLD2 = '#B8860B'
DARK_GOLD = '#3D2E00'
TEXT = '#FFFFFF'
MUTED = '#8B7355'
BORDER = '#2A2200'

app = dash.Dash(__name__, suppress_callback_exceptions=True)

app.index_string = '''<!DOCTYPE html>
<html>
<head>
<title>CineStats - Movie Ratings</title>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: "Segoe UI", Arial, sans-serif; background: #0A0A0A; color: white; overflow-x: hidden; }
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #000; }
::-webkit-scrollbar-thumb { background: #FFD700; border-radius: 3px; }

/* Sidebar */
.nav-item { display: flex; align-items: center; gap: 14px; padding: 12px 24px; font-size: 14px; border-left: 3px solid transparent; cursor: pointer; transition: all 0.2s; color: #8B7355; text-decoration: none; }
.nav-item:hover { background: #1A1500 !important; color: #FFD700 !important; border-left-color: #FFD700 !important; }
.nav-active { color: #FFD700 !important; background: #1A1500 !important; border-left: 3px solid #FFD700 !important; }
.nav-label { font-size: 10px; letter-spacing: 2px; color: #4A4030; padding: 20px 24px 8px; font-weight: 700; }

/* Movie cards */
.movie-card { cursor: pointer; text-align: center; background: #0F0F00; border-radius: 10px; padding: 8px 8px 10px; border: 1.5px solid #2A2200; transition: all 0.3s; }
.movie-card:hover { transform: translateY(-4px); border-color: #FFD700 !important; box-shadow: 0 6px 20px rgba(255,215,0,0.25) !important; }

/* KPI */
.kpi-card { background: #1A1500; border: 2px solid #2A2200; border-radius: 10px; padding: 14px; text-align: center; transition: all 0.25s; flex: 1; }
.kpi-card:hover { border-color: #FFD700 !important; transform: translateY(-2px); }

/* Stat box */
.stat-box { background: #1A1500; border: 1px solid #B8860B; border-radius: 10px; padding: 14px 18px; }
.stat-item { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.stat-item:last-child { margin-bottom: 0; }
.stat-line { width: 24px; height: 3px; border-radius: 2px; flex-shrink: 0; }
.stat-label { color: #8B7355; font-size: 11px; font-weight: 600; min-width: 50px; }
.stat-value { color: #FFD700; font-size: 14px; font-weight: 800; }
.stat-title { color: #FFD700; font-size: 12px; font-weight: 700; margin-bottom: 10px; letter-spacing: 1px; }

/* Filter label */
.filter-label { color: #FFD700; font-size: 11px; font-weight: 700; letter-spacing: 1px; margin-bottom: 5px; display: block; }

/* Fix dropdown white bg — old Dash Select AND new react-select */
.Select-control, .Select-control:hover { background-color: #1A1500 !important; border-color: #B8860B !important; color: #FFD700 !important; }
.Select-value-label { color: #FFD700 !important; }
.Select-placeholder { color: #8B7355 !important; }
.Select-menu-outer { background-color: #1A1500 !important; border-color: #B8860B !important; z-index: 9999 !important; }
.Select-option { color: #FFD700 !important; background-color: #1A1500 !important; font-size: 13px !important; }
.Select-option.is-focused { background-color: #2A2000 !important; }
.Select-option.is-selected { background-color: #3D2E00 !important; }
.Select-arrow { border-top-color: #FFD700 !important; }
.VirtualizedSelectFocusedOption { background-color: #2A2000 !important; }
.dash-dropdown .Select.is-open .Select-control { background-color: #1A1500 !important; }
/* New Dash 2.x react-select classes */
.dash-dropdown { background-color: #1A1500 !important; }
.dash-dropdown > div { background-color: #1A1500 !important; border-color: #B8860B !important; }
.dash-dropdown input { background-color: #1A1500 !important; color: #FFD700 !important; }
[class*="container"] { background-color: #1A1500 !important; }
[class*="control"] { background-color: #1A1500 !important; border-color: #B8860B !important; }
[class*="singleValue"] { color: #FFD700 !important; }
[class*="placeholder"] { color: #8B7355 !important; }
[class*="menu"] { background-color: #1A1500 !important; border: 1px solid #B8860B !important; z-index: 9999 !important; }
[class*="option"] { background-color: #1A1500 !important; color: #FFD700 !important; }
[class*="option"]:hover, [class*="option--is-focused"] { background-color: #2A2000 !important; }
[class*="option--is-selected"] { background-color: #3D2E00 !important; }
[class*="indicatorSeparator"] { background-color: #B8860B !important; }
[class*="dropdownIndicator"] { color: #FFD700 !important; }
[class*="Input"] { color: #FFD700 !important; }
/* Slider tooltip */
.rc-slider-tooltip-inner { background-color: #1A1500 !important; border: 1px solid #B8860B !important; color: #FFD700 !important; }
/* Stat box line decorators */
.stat-mean { background: #FFD700; }
.stat-median { background: #FFFFFF; }
.stat-mode { background: #B8860B; }

input::placeholder { color: #4A4030; }

/* DataTable */
.dash-table-container .dash-spreadsheet-container .dash-spreadsheet-inner td { background-color: #1A1500 !important; color: #FFD700 !important; border-color: #2A2200 !important; font-size: 12px !important; }
.dash-table-container .dash-spreadsheet-container .dash-spreadsheet-inner th { background-color: #2A1F00 !important; color: #FFD700 !important; font-weight: 700 !important; border-color: #B8860B !important; }
.dash-table-container .dash-spreadsheet-container .dash-spreadsheet-inner tr:hover td { background-color: #2A2000 !important; }
.dash-filter input { background-color: #0A0A0A !important; color: #FFD700 !important; border-color: #B8860B !important; }
.previous-page button, .next-page button, .last-page button, .first-page button { color: #FFD700 !important; background: #1A1500 !important; border-color: #B8860B !important; }
.page-number input { color: #FFD700 !important; background: #1A1500 !important; }
</style>
<script>
var sectionNavMap = {
  "section-overview": "nav-overview",
  "section-filters":  "nav-filters",
  "section-carousel": "nav-carousel",
  "section-charts":   "nav-charts",
  "section-stats":    "nav-stats",
  "section-table":    "nav-table"
};
function scrollToSection(sectionId, navId) {
    var main = document.getElementById("main-scroll");
    var target = document.getElementById(sectionId);
    if (target && main) {
        main.scrollTo({ top: target.offsetTop - 20, behavior: "smooth" });
    }
    document.querySelectorAll(".nav-item").forEach(function(n){ n.classList.remove("nav-active"); });
    var navEl = document.getElementById(navId);
    if (navEl) navEl.classList.add("nav-active");
}
document.addEventListener("DOMContentLoaded", function() {
    var main = document.getElementById("main-scroll");
    if (!main) return;
    main.addEventListener("scroll", function() {
        var sections = Object.keys(sectionNavMap);
        var scrollTop = main.scrollTop;
        for (var i = sections.length - 1; i >= 0; i--) {
            var sec = document.getElementById(sections[i]);
            if (sec && scrollTop >= sec.offsetTop - 80) {
                document.querySelectorAll(".nav-item").forEach(function(n){ n.classList.remove("nav-active"); });
                var navEl = document.getElementById(sectionNavMap[sections[i]]);
                if (navEl) navEl.classList.add("nav-active");
                break;
            }
        }
    }, { passive: true });
});
</script>
</head>
<body>
{%app_entry%}
<footer>{%config%}{%scripts%}{%renderer%}</footer>
</body>
</html>'''

app.layout = html.Div(
    style={'display': 'flex', 'minHeight': '100vh', 'backgroundColor': BG},
    children=[

        # ── SIDEBAR ──
        html.Div(
            style={'width': '240px', 'minWidth': '240px', 'backgroundColor': SIDEBAR,
                   'borderRight': '1px solid #1A1A00', 'display': 'flex',
                   'flexDirection': 'column', 'padding': '24px 0',
                   'position': 'fixed', 'top': '0', 'left': '0',
                   'height': '100vh', 'overflowY': 'auto', 'zIndex': '100'},
            children=[
                html.Div(style={'padding': '0 24px 32px'},
                         children=[
                             html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '12px'},
                                      children=[
                                          html.Div(style={'width': '40px', 'height': '40px', 'borderRadius': '10px',
                                                          'backgroundColor': DARK_GOLD, 'border': '1px solid ' + GOLD2,
                                                          'display': 'flex', 'alignItems': 'center', 'justifyContent': 'center', 'fontSize': '20px'},
                                                   children=['🎬']),
                                          html.Div(children=[
                                              html.Div('CINESTATS', style={'color': GOLD, 'fontWeight': '900', 'fontSize': '16px', 'letterSpacing': '2px'}),
                                              html.Div('ANALYTICS', style={'color': MUTED, 'fontSize': '9px', 'letterSpacing': '3px', 'marginTop': '2px'}),
                                          ])
                                      ])
                         ]),

                html.Div('NAVIGATION', className='nav-label'),
                html.Div(id='nav-overview', className='nav-item nav-active', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('⊙', style={'fontSize': '16px'}), html.Span('Overview'),
                                   html.Span('Live', style={'marginLeft': 'auto', 'backgroundColor': '#B8860B',
                                                             'color': '#000', 'fontSize': '10px',
                                                             'padding': '2px 8px', 'borderRadius': '10px', 'fontWeight': '700'})]),
                html.Div(id='nav-filters', className='nav-item', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('≡', style={'fontSize': '16px'}), html.Span('Filters')]),
                html.Div(id='nav-carousel', className='nav-item', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('◈', style={'fontSize': '16px'}), html.Span('Top Rated')]),

                html.Div('EXPLORE', className='nav-label'),
                html.Div(id='nav-charts', className='nav-item', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('⊞', style={'fontSize': '16px'}), html.Span('Charts')]),
                html.Div(id='nav-stats', className='nav-item', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('◷', style={'fontSize': '16px'}), html.Span('Statistics')]),
                html.Div(id='nav-table', className='nav-item', n_clicks=0,
                         style={'cursor': 'pointer'},
                         children=[html.Span('🌐', style={'fontSize': '16px'}), html.Span('Data Table')]),

                html.Div('SETTINGS', className='nav-label'),
                html.Div(className='nav-item', children=[html.Span('⊕', style={'fontSize': '16px'}), html.Span('New Dataset')]),
                html.Div(className='nav-item', children=[html.Span('⚙', style={'fontSize': '16px'}), html.Span('Preferences')]),

                html.Div(style={'marginTop': 'auto', 'padding': '20px 24px', 'borderTop': '1px solid #1A1A00'},
                         children=[
                             html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '8px', 'marginBottom': '5px'},
                                      children=[
                                          html.Div(style={'width': '7px', 'height': '7px', 'borderRadius': '50%', 'backgroundColor': GOLD}),
                                          html.Span('Dataset Active', style={'color': GOLD, 'fontSize': '11px', 'fontWeight': '600'}),
                                      ]),
                             html.Div('imdb_top_1000.csv', style={'color': MUTED, 'fontSize': '11px', 'marginBottom': '2px'}),
                             html.Div('1000 movies loaded', style={'color': MUTED, 'fontSize': '11px'}),
                         ]),
            ]
        ),

        # ── MAIN (offset for fixed sidebar) ──
        html.Div(id='main-scroll', style={'flex': '1', 'marginLeft': '240px', 'overflowY': 'auto', 'padding': '24px 28px'},
                 children=[

            # OVERVIEW
            html.Div(id='section-overview', style={'marginBottom': '20px'},
                     children=[
                html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'alignItems': 'center', 'marginBottom': '20px'},
                         children=[
                             html.Div(children=[
                                 html.H1(children=[
                                     html.Span('MOVIE RATING ', style={'color': TEXT, 'fontSize': '24px', 'fontWeight': '900', 'letterSpacing': '2px'}),
                                     html.Span('OVERVIEW', style={'color': GOLD, 'fontSize': '24px', 'fontWeight': '900', 'letterSpacing': '2px'}),
                                 ]),
                                 html.P('imdb_top_1000.csv · 1000 movies', style={'color': MUTED, 'fontSize': '12px', 'marginTop': '4px'}),
                             ]),
                             html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '8px',
                                             'backgroundColor': DARK_GOLD, 'border': '1px solid ' + GOLD2,
                                             'borderRadius': '20px', 'padding': '7px 16px'},
                                      children=[
                                          html.Div(style={'width': '7px', 'height': '7px', 'borderRadius': '50%', 'backgroundColor': GOLD}),
                                          html.Span('Live Data', style={'color': GOLD, 'fontSize': '12px', 'fontWeight': '600'}),
                                      ]),
                         ]),

                # TRENDING #1
                html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '8px', 'marginBottom': '10px'},
                         children=[html.Span('↑', style={'color': GOLD, 'fontSize': '16px'}),
                                   html.H3('Trending Now', style={'color': TEXT, 'fontSize': '15px', 'fontWeight': '700'}),
                                   html.Span('#1 TOP RATED', style={'backgroundColor': DARK_GOLD, 'color': GOLD, 'fontSize': '10px', 'padding': '2px 10px', 'borderRadius': '10px', 'fontWeight': '700', 'border': '1px solid ' + GOLD2})]),
                html.Div(style={'background': 'linear-gradient(135deg, #1A1500 0%, #2A1F00 100%)', 'borderRadius': '14px', 'padding': '18px', 'border': '1px solid ' + GOLD2, 'marginBottom': '16px'},
                         children=[
                             html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'alignItems': 'flex-start'},
                                      children=[
                                          html.Div(style={'flex': '1', 'paddingRight': '16px'}, children=[
                                              html.Div(style={'display': 'inline-flex', 'backgroundColor': DARK_GOLD, 'border': '1px solid ' + GOLD, 'borderRadius': '20px', 'padding': '2px 10px', 'marginBottom': '10px'},
                                                       children=[html.Span('#1 TRENDING', style={'color': GOLD, 'fontSize': '10px', 'fontWeight': '700'})]),
                                              html.H2(str(top1['Movie_Name']).upper(), style={'color': TEXT, 'fontSize': '20px', 'fontWeight': '900', 'marginBottom': '10px', 'lineHeight': '1.2'}),
                                              html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '8px', 'marginBottom': '10px', 'flexWrap': 'wrap'},
                                                       children=[
                                                           html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '4px', 'backgroundColor': GOLD2, 'borderRadius': '6px', 'padding': '3px 10px'},
                                                                    children=[html.Span('★', style={'color': GOLD}), html.Span(str(top1['Rating']), style={'color': GOLD, 'fontWeight': '800', 'fontSize': '15px'}), html.Span('IMDB', style={'color': '#FFF8DC', 'fontSize': '9px', 'marginLeft': '3px'})]),
                                                           html.Div(str(top1['Genre']).split(',')[0].strip(), style={'color': GOLD, 'border': '1px solid ' + GOLD2, 'borderRadius': '6px', 'padding': '3px 8px', 'fontSize': '11px'}),
                                                           html.Span(str(int(top1['Year'])), style={'color': MUTED, 'fontSize': '12px'}),
                                                       ]),
                                              html.P(str(top1.get('Overview', ''))[:160] + '...', style={'color': MUTED, 'fontSize': '12px', 'lineHeight': '1.6'}),
                                          ]),
                                          html.Img(src=str(top1.get('Poster_Link', '')), style={'width': '100px', 'height': '145px', 'objectFit': 'cover', 'borderRadius': '10px', 'border': '2px solid ' + GOLD, 'flexShrink': '0'}),
                                      ])
                         ]),

                # 5 KPI
                html.Div(style={'display': 'flex', 'gap': '10px', 'flexWrap': 'wrap'},
                         children=[
                             html.Div(className='kpi-card', children=[html.P('Total Movies', style={'color': GOLD2, 'margin': '0', 'fontSize': '11px'}), html.H2(str(len(df)), style={'color': GOLD, 'margin': '4px 0 0', 'fontSize': '22px'})]),
                             html.Div(className='kpi-card', children=[html.P('Avg Rating', style={'color': GOLD2, 'margin': '0', 'fontSize': '11px'}), html.H2(str(round(df['Rating'].mean(), 2)), style={'color': GOLD, 'margin': '4px 0 0', 'fontSize': '22px'})]),
                             html.Div(className='kpi-card', children=[html.P('Total Genres', style={'color': GOLD2, 'margin': '0', 'fontSize': '11px'}), html.H2(str(genre_df.nunique()), style={'color': GOLD, 'margin': '4px 0 0', 'fontSize': '22px'})]),
                             html.Div(className='kpi-card', children=[html.P('Total Directors', style={'color': GOLD2, 'margin': '0', 'fontSize': '11px'}), html.H2(str(df['Director'].nunique()), style={'color': GOLD, 'margin': '4px 0 0', 'fontSize': '22px'})]),
                             html.Div(className='kpi-card', children=[html.P('Year Range', style={'color': GOLD2, 'margin': '0', 'fontSize': '11px'}), html.H2(f"{df['Year'].min()}-{df['Year'].max()}", style={'color': GOLD, 'margin': '4px 0 0', 'fontSize': '18px'})]),
                         ]),
            ]),

            # SEARCH + FILTERS
            html.Div(id='section-filters', style={'marginBottom': '16px'},
                     children=[
                html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '10px', 'marginBottom': '12px'},
                         children=[
                             html.Div(style={'display': 'flex', 'alignItems': 'center', 'flex': '1',
                                             'backgroundColor': CARD, 'border': '1px solid ' + GOLD2,
                                             'borderRadius': '30px', 'padding': '8px 16px', 'gap': '8px'},
                                      children=[
                                          html.Span('🔍', style={'fontSize': '14px', 'opacity': '0.5'}),
                                          dcc.Input(id='search-input', type='text', placeholder='Search movies, genres, directors...', debounce=True,
                                                    style={'flex': '1', 'backgroundColor': 'transparent', 'border': 'none', 'color': TEXT, 'fontSize': '13px', 'outline': 'none', 'width': '100%'}),
                                      ]),
                             html.Div(id='movie-count-badge', style={'backgroundColor': GOLD2, 'color': '#000', 'borderRadius': '20px', 'padding': '6px 14px', 'fontSize': '12px', 'fontWeight': '800', 'whiteSpace': 'nowrap'}),
                         ]),

                html.Div(style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '14px 18px'},
                         children=[
                             html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '6px', 'marginBottom': '12px'},
                                      children=[html.Span('⊿', style={'color': GOLD, 'fontSize': '14px'}),
                                                html.Span('Filters', style={'color': GOLD, 'fontSize': '13px', 'fontWeight': '700'})]),
                             html.Div(style={'display': 'flex', 'gap': '14px', 'flexWrap': 'wrap', 'alignItems': 'flex-end'},
                                      children=[
                                          html.Div(children=[
                                              html.Label('🎭 Genre', className='filter-label'),
                                              dcc.Dropdown(id='genre-filter',
                                                           options=[{'label': g, 'value': g} for g in all_genres],
                                                           value='All', clearable=False,
                                                           style={'width': '155px', 'fontSize': '13px',
                                                                  'backgroundColor': '#1A1500', 'color': GOLD},
                                                           optionHeight=35)
                                          ]),
                                          html.Div(children=[
                                              html.Label('🌐 Language', className='filter-label'),
                                              dcc.Dropdown(id='lang-filter',
                                                           options=[{'label': l, 'value': l} for l in LANGS],
                                                           value='All Languages', clearable=False,
                                                           style={'width': '155px', 'fontSize': '13px',
                                                                  'backgroundColor': '#1A1500', 'color': GOLD},
                                                           optionHeight=35)
                                          ]),
                                          html.Div(style={'flex': '1', 'minWidth': '240px'}, children=[
                                              html.Label('📅 Year Range', className='filter-label'),
                                              dcc.RangeSlider(id='year-filter',
                                                              min=df['Year'].min(), max=df['Year'].max(),
                                                              value=[df['Year'].min(), df['Year'].max()],
                                                              marks={str(y): {'label': str(y), 'style': {'color': MUTED, 'fontSize': '9px'}} for y in range(df['Year'].min(), df['Year'].max() + 1, 10)},
                                                              step=1, tooltip={'placement': 'bottom', 'always_visible': True})
                                          ]),
                                          html.Div(style={'flex': '1', 'minWidth': '160px'}, children=[
                                              html.Label('⭐ Min Rating', className='filter-label'),
                                              dcc.Slider(id='rating-filter', min=1, max=10, step=0.1, value=1,
                                                         marks={i: {'label': str(i), 'style': {'color': MUTED, 'fontSize': '9px'}} for i in [1, 3, 5, 7, 9, 10]},
                                                         tooltip={'placement': 'bottom', 'always_visible': True})
                                          ]),
                                      ]),
                             html.Div(id='filter-reflect', style={'marginTop': '10px', 'display': 'flex', 'gap': '6px', 'flexWrap': 'wrap'}),
                         ]),
            ]),

            # CAROUSEL
            html.Div(id='section-carousel', style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '16px', 'marginBottom': '16px'},
                     children=[
                         html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'alignItems': 'center', 'marginBottom': '12px'},
                                  children=[
                                      html.Div(children=[
                                          html.H3('Top Rated Movies', style={'color': GOLD, 'fontSize': '15px', 'fontWeight': '700'}),
                                          html.P('Click poster to view details', style={'color': MUTED, 'fontSize': '11px', 'marginTop': '2px'}),
                                      ]),
                                      html.Div(style={'display': 'flex', 'gap': '6px', 'alignItems': 'center'},
                                               children=[
                                                   html.Button('Prev', id='prev-btn', n_clicks=0, style={'backgroundColor': DARK_GOLD, 'color': GOLD, 'border': '1px solid ' + GOLD2, 'borderRadius': '6px', 'padding': '5px 14px', 'cursor': 'pointer', 'fontSize': '12px', 'fontWeight': '700'}),
                                                   html.Span(id='carousel-counter', style={'color': MUTED, 'fontSize': '11px', 'minWidth': '50px', 'textAlign': 'center'}),
                                                   html.Button('Next', id='next-btn', n_clicks=0, style={'backgroundColor': DARK_GOLD, 'color': GOLD, 'border': '1px solid ' + GOLD2, 'borderRadius': '6px', 'padding': '5px 14px', 'cursor': 'pointer', 'fontSize': '12px', 'fontWeight': '700'}),
                                               ]),
                                  ]),
                         html.Div(id='carousel-track', style={'display': 'grid', 'gridTemplateColumns': 'repeat(5, 1fr)', 'gap': '12px'}),
                         dcc.Store(id='carousel-index', data=0),
                     ]),

            # MOVIE DETAIL
            html.Div(id='movie-detail', style={'display': 'none'},
                     children=[
                         html.Div(style={'backgroundColor': DARK_GOLD, 'border': '2px solid ' + GOLD, 'borderRadius': '10px', 'padding': '16px', 'marginBottom': '16px', 'display': 'flex', 'gap': '16px'},
                                  children=[
                                      html.Img(id='detail-poster', src='', style={'width': '100px', 'height': '145px', 'objectFit': 'cover', 'borderRadius': '8px', 'border': '2px solid ' + GOLD, 'flexShrink': '0'}),
                                      html.Div(children=[
                                          html.H2(id='detail-title', style={'color': GOLD, 'margin': '0 0 6px', 'fontSize': '18px'}),
                                          html.P(id='detail-rating', style={'color': GOLD2, 'fontSize': '14px', 'margin': '3px 0', 'fontWeight': '700'}),
                                          html.P(id='detail-genre', style={'color': GOLD, 'margin': '3px 0', 'fontSize': '12px'}),
                                          html.P(id='detail-director', style={'color': TEXT, 'margin': '3px 0', 'fontSize': '12px'}),
                                          html.P(id='detail-cast', style={'color': TEXT, 'margin': '3px 0', 'fontSize': '12px'}),
                                          html.Div(style={'display': 'flex', 'gap': '16px'}, children=[html.P(id='detail-year', style={'color': MUTED, 'fontSize': '11px'}), html.P(id='detail-votes', style={'color': MUTED, 'fontSize': '11px'})]),
                                          html.P(id='detail-overview', style={'color': MUTED, 'fontSize': '11px', 'lineHeight': '1.6', 'marginTop': '6px', 'maxWidth': '500px'}),
                                      ])
                                  ])
                     ]),

            # CHARTS + STATS
            html.Div(id='section-charts', style={'marginBottom': '16px'},
                     children=[
                         # Charts grid + stat box side by side
                         html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 280px', 'gap': '12px', 'marginBottom': '10px'},
                                  children=[
                                      # Charts 2x2
                                      html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '10px'},
                                               children=[
                                                   html.Div(style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '12px'},
                                                            children=[html.H4('Rating Distribution', style={'color': GOLD, 'marginBottom': '6px', 'fontSize': '13px'}),
                                                                      dcc.Graph(id='hist-chart', config={'displayModeBar': False, 'responsive': True}, style={'height': '200px', 'width': '100%'})]),
                                                   html.Div(style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '12px'},
                                                            children=[html.H4('Top Genres', style={'color': GOLD, 'marginBottom': '6px', 'fontSize': '13px'}),
                                                                      dcc.Graph(id='genre-chart', config={'displayModeBar': False, 'responsive': True}, style={'height': '200px', 'width': '100%'})]),
                                                   html.Div(style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '12px'},
                                                            children=[html.H4('Movies Per Year', style={'color': GOLD, 'marginBottom': '6px', 'fontSize': '13px'}),
                                                                      dcc.Graph(id='year-chart', config={'displayModeBar': False, 'responsive': True}, style={'height': '200px', 'width': '100%'})]),
                                                   html.Div(style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '12px'},
                                                            children=[html.H4('Votes vs Rating', style={'color': GOLD, 'marginBottom': '6px', 'fontSize': '13px'}),
                                                                      dcc.Graph(id='scatter-chart', config={'displayModeBar': False, 'responsive': True}, style={'height': '200px', 'width': '100%'})]),
                                               ]),

                                      # STAT BOX — mean/median/mode
                                      html.Div(id='section-stats',
                                               style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2,
                                                      'borderRadius': '10px', 'padding': '16px',
                                                      'display': 'flex', 'flexDirection': 'column', 'justifyContent': 'center'},
                                               children=[
                                                   html.Div('📊 STATISTICS', style={'color': GOLD, 'fontSize': '12px', 'fontWeight': '700', 'letterSpacing': '1px', 'marginBottom': '16px'}),
                                                   html.Div(id='stat-box'),
                                               ]),
                                  ]),
                     ]),

            # DATA TABLE
            html.Div(id='section-table',
                     style={'backgroundColor': CARD, 'border': '1px solid ' + GOLD2, 'borderRadius': '10px', 'padding': '16px', 'marginBottom': '16px'},
                     children=[
                         html.Div(style={'display': 'flex', 'alignItems': 'center', 'gap': '8px', 'marginBottom': '12px'},
                                  children=[
                                      html.Span('⊞', style={'color': GOLD, 'fontSize': '16px'}),
                                      html.H3('Movie Data Table', style={'color': GOLD, 'fontSize': '15px', 'fontWeight': '700'}),
                                      html.Span('Sort • Search • Filter each column', style={'color': MUTED, 'fontSize': '11px', 'marginLeft': '8px'}),
                                  ]),
                         html.Div(id='data-table-container'),
                     ]),
        ]),
    ]
)

CARDS_PER_PAGE = 5

# Clientside callback: nav click → scroll main div to section
app.clientside_callback(
    """
    function(ov, fi, ca, ch, st, tb) {
        var map = {
            0: ['section-overview', 'nav-overview'],
            1: ['section-filters',  'nav-filters'],
            2: ['section-carousel', 'nav-carousel'],
            3: ['section-charts',   'nav-charts'],
            4: ['section-stats',    'nav-stats'],
            5: ['section-table',    'nav-table']
        };
        var ctx = window.dash_clientside.callback_context;
        if (!ctx || !ctx.triggered || ctx.triggered.length === 0) return window.dash_clientside.no_update;
        var triggerId = ctx.triggered[0].prop_id.split('.')[0];
        var navIds = ['nav-overview','nav-filters','nav-carousel','nav-charts','nav-stats','nav-table'];
        var secIds = ['section-overview','section-filters','section-carousel','section-charts','section-stats','section-table'];
        var idx = navIds.indexOf(triggerId);
        if (idx < 0) return window.dash_clientside.no_update;
        var main = document.getElementById('main-scroll');
        var target = document.getElementById(secIds[idx]);
        if (main && target) { main.scrollTo({top: target.offsetTop - 20, behavior: 'smooth'}); }
        navIds.forEach(function(nid) {
            var el = document.getElementById(nid);
            if (el) { el.className = el.className.replace(' nav-active','').replace('nav-active','').trim() + (nid === triggerId ? ' nav-active' : ''); }
        });
        return window.dash_clientside.no_update;
    }
    """,
    Output('nav-overview', 'style'),
    Input('nav-overview', 'n_clicks'),
    Input('nav-filters',  'n_clicks'),
    Input('nav-carousel', 'n_clicks'),
    Input('nav-charts',   'n_clicks'),
    Input('nav-stats',    'n_clicks'),
    Input('nav-table',    'n_clicks'),
    prevent_initial_call=True,
)


def get_filtered(genre, year_range, min_rating, search=''):
    filtered = df.copy()
    if genre != 'All':
        filtered = filtered[filtered['Genre'].str.contains(genre, na=False)]
    filtered = filtered[
        (filtered['Year'] >= year_range[0]) &
        (filtered['Year'] <= year_range[1]) &
        (filtered['Rating'] >= min_rating)
    ]
    if search:
        mask = (
            filtered['Movie_Name'].str.contains(search, case=False, na=False) |
            filtered['Genre'].str.contains(search, case=False, na=False) |
            filtered['Director'].str.contains(search, case=False, na=False)
        )
        filtered = filtered[mask]
    return filtered


@app.callback(
    Output('movie-count-badge', 'children'),
    Output('filter-reflect', 'children'),
    Input('genre-filter', 'value'),
    Input('lang-filter', 'value'),
    Input('year-filter', 'value'),
    Input('rating-filter', 'value'),
    Input('search-input', 'value'),
)
def update_badge(genre, lang, year_range, min_rating, search):
    filtered = get_filtered(genre, year_range, min_rating or 1, search or '')
    active = []
    if genre != 'All':
        active.append(('Genre', genre))
    if lang != 'All Languages':
        active.append(('Language', lang))
    if year_range[0] != df['Year'].min() or year_range[1] != df['Year'].max():
        active.append(('Year', f"{year_range[0]}-{year_range[1]}"))
    if min_rating and min_rating > 1:
        active.append(('Min Rating', str(min_rating)))
    if search:
        active.append(('Search', search))

    if not active:
        pills = [html.Span('No filters active - showing all movies', style={'color': MUTED, 'fontSize': '11px', 'fontStyle': 'italic'})]
    else:
        pills = [html.Div(
            style={'display': 'inline-flex', 'alignItems': 'center', 'gap': '4px',
                   'backgroundColor': DARK_GOLD, 'border': '1px solid ' + GOLD2, 'borderRadius': '20px', 'padding': '3px 10px'},
            children=[html.Span(l + ':', style={'color': GOLD2, 'fontSize': '10px', 'fontWeight': '700'}),
                      html.Span(str(v), style={'color': GOLD, 'fontSize': '11px', 'fontWeight': '600'})])
            for l, v in active]

    return f"{len(filtered)} movies", pills


@app.callback(
    Output('carousel-index', 'data'),
    Input('prev-btn', 'n_clicks'),
    Input('next-btn', 'n_clicks'),
    Input('carousel-index', 'data'),
    Input('genre-filter', 'value'),
    Input('year-filter', 'value'),
    Input('rating-filter', 'value'),
    Input('search-input', 'value'),
    prevent_initial_call=False
)
def update_index(prev, nxt, current, genre, year_range, min_rating, search):
    filtered = get_filtered(genre, year_range, min_rating or 1, search or '')
    total_pages = max(1, (len(filtered) - 1) // CARDS_PER_PAGE + 1)
    ctx = dash.callback_context
    if not ctx.triggered:
        return 0
    trigger = ctx.triggered[0]['prop_id']
    if 'next-btn' in trigger:
        return min(current + 1, total_pages - 1)
    elif 'prev-btn' in trigger:
        return max(current - 1, 0)
    return 0


@app.callback(
    Output('carousel-track', 'children'),
    Output('carousel-counter', 'children'),
    Input('carousel-index', 'data'),
    Input('genre-filter', 'value'),
    Input('year-filter', 'value'),
    Input('rating-filter', 'value'),
    Input('search-input', 'value'),
)
def render_carousel(page, genre, year_range, min_rating, search):
    filtered = get_filtered(genre, year_range, min_rating or 1, search or '')
    top_movies = filtered.nlargest(len(filtered), 'Rating').reset_index(drop=True)
    total_pages = max(1, (len(top_movies) - 1) // CARDS_PER_PAGE + 1)
    start = page * CARDS_PER_PAGE
    page_movies = top_movies.iloc[start:start + CARDS_PER_PAGE]
    cards = []
    for i, row in page_movies.iterrows():
        name = str(row['Movie_Name'])
        short = name[:15] + '...' if len(name) > 15 else name
        cards.append(html.Div(
            id={'type': 'poster-card', 'index': i}, n_clicks=0, className='movie-card',
            children=[
                html.Img(src=str(row.get('Poster_Link', '')),
                         style={'width': '100%', 'height': '240px', 'objectFit': 'cover',
                                'objectPosition': 'center top', 'borderRadius': '7px',
                                'border': '1.5px solid ' + GOLD2, 'marginBottom': '8px', 'display': 'block'}),
                html.P(short, style={'color': TEXT, 'fontSize': '11px', 'fontWeight': '700', 'marginBottom': '3px', 'lineHeight': '1.2'}),
                html.Div(style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center', 'gap': '3px', 'marginBottom': '2px'},
                         children=[html.Span('★', style={'color': GOLD, 'fontSize': '12px'}), html.Span(str(row['Rating']), style={'color': GOLD, 'fontSize': '12px', 'fontWeight': '800'})]),
                html.P(str(row['Genre']).split(',')[0].strip(), style={'color': GOLD2, 'fontSize': '10px', 'margin': '0'}),
            ]
        ))
    return cards, f"{page + 1} / {total_pages}"


@app.callback(
    Output('movie-detail', 'style'),
    Output('detail-poster', 'src'),
    Output('detail-title', 'children'),
    Output('detail-rating', 'children'),
    Output('detail-genre', 'children'),
    Output('detail-director', 'children'),
    Output('detail-cast', 'children'),
    Output('detail-year', 'children'),
    Output('detail-votes', 'children'),
    Output('detail-overview', 'children'),
    Input({'type': 'poster-card', 'index': dash.ALL}, 'n_clicks'),
    Input('genre-filter', 'value'),
    Input('year-filter', 'value'),
    Input('rating-filter', 'value'),
    Input('search-input', 'value'),
    prevent_initial_call=True
)
def show_detail(n_clicks, genre, year_range, min_rating, search):
    ctx = dash.callback_context
    if not ctx.triggered:
        return [{'display': 'none'}] + [''] * 9
    trigger = ctx.triggered[0]['prop_id']
    if 'poster-card' not in trigger:
        return [{'display': 'none'}] + [''] * 9
    if all(n == 0 for n in n_clicks):
        return [{'display': 'none'}] + [''] * 9
    filtered = get_filtered(genre, year_range, min_rating or 1, search or '')
    top_movies = filtered.nlargest(len(filtered), 'Rating').reset_index(drop=True)
    idx = json.loads(trigger.split('.')[0])['index']
    if idx >= len(top_movies):
        return [{'display': 'none'}] + [''] * 9
    row = top_movies.iloc[idx]
    return (
        {'display': 'block'},
        str(row.get('Poster_Link', '')),
        str(row['Movie_Name']),
        f"Rating: {row['Rating']} / 10",
        f"Genre: {row['Genre']}",
        f"Director: {row['Director']}",
        f"Cast: {row['Star1']}, {row['Star2']}, {row['Star3']}",
        f"Year: {int(row['Year'])}",
        f"Votes: {int(row['Votes']):,}",
        str(row['Overview'])
    )


@app.callback(
    Output('hist-chart', 'figure'),
    Output('genre-chart', 'figure'),
    Output('year-chart', 'figure'),
    Output('scatter-chart', 'figure'),
    Output('stat-box', 'children'),
    Output('data-table-container', 'children'),
    Input('genre-filter', 'value'),
    Input('year-filter', 'value'),
    Input('rating-filter', 'value'),
    Input('search-input', 'value'),
)
def update_all(genre, year_range, min_rating, search):
    filtered = get_filtered(genre, year_range, min_rating or 1, search or '')

    mean_val = round(filtered['Rating'].mean(), 2) if len(filtered) > 0 else 0
    median_val = round(filtered['Rating'].median(), 2) if len(filtered) > 0 else 0
    mode_val = round(float(filtered['Rating'].mode()[0]), 2) if len(filtered) > 0 else 0
    std_val = round(filtered['Rating'].std(), 2) if len(filtered) > 0 else 0
    min_val = round(filtered['Rating'].min(), 2) if len(filtered) > 0 else 0
    max_val = round(filtered['Rating'].max(), 2) if len(filtered) > 0 else 0

    base = dict(paper_bgcolor=CARD, plot_bgcolor=CARD, font_color=TEXT,
                margin=dict(t=10, b=35, l=35, r=10), autosize=True, height=185)

    # Histogram with mean/median/mode
    hist = go.Figure()
    hist.add_trace(go.Histogram(x=filtered['Rating'], nbinsx=20, marker_color=GOLD,
                                marker_line_color=BG, marker_line_width=1, name='Rating'))
    hist.add_vline(x=mean_val, line_color='#FFD700', line_width=2, line_dash='solid',
                   annotation_text=f'Mean {mean_val}', annotation_font_color=GOLD, annotation_font_size=9)
    hist.add_vline(x=median_val, line_color='#FFFFFF', line_width=2, line_dash='dash',
                   annotation_text=f'Median {median_val}', annotation_font_color='#FFFFFF', annotation_font_size=9)
    hist.add_vline(x=mode_val, line_color='#B8860B', line_width=2, line_dash='dot',
                   annotation_text=f'Mode {mode_val}', annotation_font_color=GOLD2, annotation_font_size=9)
    hist.update_layout(**base)

    gc = filtered['Genre'].str.split(',').explode().str.strip().value_counts().head(8).reset_index()
    gc.columns = ['Genre', 'Count']
    genre_fig = px.bar(gc, x='Count', y='Genre', orientation='h', color_discrete_sequence=[GOLD2]).update_layout(**base, yaxis={'categoryorder': 'total ascending'})

    yd = filtered.groupby('Year').size().reset_index(name='Count')
    year_fig = px.line(yd, x='Year', y='Count', color_discrete_sequence=[GOLD]).update_layout(**base)
    year_fig.update_traces(fill='tozeroy', fillcolor='rgba(255,215,0,0.07)')

    scatter = px.scatter(filtered, x='Votes', y='Rating', hover_name='Movie_Name', color_discrete_sequence=[GOLD2]).update_layout(**base)

    # Stat box content
    stat_items = [
        ('Mean',    mean_val,      GOLD,    'stat-mean',   '──'),
        ('Median',  median_val,    TEXT,    'stat-median', '- -'),
        ('Mode',    mode_val,      GOLD2,   'stat-mode',   '···'),
        ('Std Dev', std_val,       MUTED,   '',            ''),
        ('Min',     min_val,       MUTED,   '',            ''),
        ('Max',     max_val,       MUTED,   '',            ''),
        ('Count',   len(filtered), GOLD,    '',            ''),
    ]
    stat_box_content = []
    for label, val, color, cls, line_style in stat_items:
        is_last = (label == 'Count')
        row_children = []
        if cls:
            row_children.append(
                html.Span(line_style, style={
                    'color': color, 'fontSize': '13px', 'fontWeight': '900',
                    'minWidth': '24px', 'letterSpacing': '1px'
                })
            )
        else:
            row_children.append(html.Span('', style={'minWidth': '24px', 'display': 'inline-block'}))
        row_children.append(
            html.Span(label, style={'color': MUTED, 'fontSize': '12px', 'fontWeight': '600', 'flex': '1'})
        )
        row_children.append(
            html.Span(str(val), style={'color': color, 'fontSize': '14px', 'fontWeight': '800'})
        )
        stat_box_content.append(
            html.Div(
                style={
                    'display': 'flex', 'alignItems': 'center', 'gap': '8px',
                    'padding': '9px 0',
                    'borderBottom': ('none' if is_last else '1px solid ' + BORDER),
                },
                children=row_children
            )
        )

    # DataTable
    table_df = filtered[['Movie_Name', 'Genre', 'Rating', 'Votes', 'Year', 'Director']].copy()
    table_df['Votes'] = table_df['Votes'].apply(lambda x: f"{int(x):,}")
    table_df = table_df.sort_values('Rating', ascending=False).reset_index(drop=True)
    table = dash_table.DataTable(
        data=table_df.to_dict('records'),
        columns=[{'name': c, 'id': c} for c in table_df.columns],
        page_size=10, page_action='native', sort_action='native', filter_action='native',
        style_table={'overflowX': 'auto'},
        style_cell={'backgroundColor': '#1A1500', 'color': GOLD, 'border': '1px solid #2A2200',
                    'fontSize': '12px', 'padding': '8px 12px', 'textAlign': 'left',
                    'maxWidth': '200px', 'overflow': 'hidden', 'textOverflow': 'ellipsis'},
        style_header={'backgroundColor': '#2A1F00', 'color': GOLD, 'fontWeight': '700',
                      'border': '1px solid ' + GOLD2, 'fontSize': '11px', 'letterSpacing': '1px'},
        style_filter={'backgroundColor': '#0A0A0A', 'color': GOLD, 'border': '1px solid ' + GOLD2},
        style_data_conditional=[
            {'if': {'row_index': 'odd'}, 'backgroundColor': '#1F1800'},
            {'if': {'state': 'active'}, 'backgroundColor': '#2A2000', 'border': '1px solid ' + GOLD},
            {'if': {'column_id': 'Rating'}, 'color': GOLD, 'fontWeight': '700'},
        ],
        filter_options={'placeholder_text': 'Filter...'},
    )

    return hist, genre_fig, year_fig, scatter, stat_box_content, table


def open_browser():
    webbrowser.open('http://127.0.0.1:8053')


if __name__ == '__main__':
    Timer(1.5, open_browser).start()
    app.run(debug=False, port=8053)