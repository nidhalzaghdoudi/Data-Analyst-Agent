import dash
from dash import html, dcc, dash_table
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import glob
import os

# ====== Chargement automatique des fichiers ======
path = r"C:\Users\zaghd\OneDrive\Desktop\data_vis_mastere"
all_files = glob.glob(os.path.join(path, "Sales_*.csv"))

df_list = []
for file in all_files:
    temp_df = pd.read_csv(file)
    month_name = os.path.basename(file).split('_')[1].replace('.csv', '')
    temp_df['Month'] = month_name
    df_list.append(temp_df)

df = pd.concat(df_list, ignore_index=True)

# ====== Nettoyage ======
df.dropna(inplace=True)
df['Price Each'] = pd.to_numeric(df['Price Each'], errors='coerce')
df['Quantity Ordered'] = pd.to_numeric(df['Quantity Ordered'], errors='coerce')
df['Sales'] = df['Quantity Ordered'] * df['Price Each']
df['City'] = df['Purchase Address'].apply(lambda x: x.split(',')[1].strip() if ',' in x else 'Unknown')

# ====== Application Dash ======
app = dash.Dash(__name__)
app.title = "Dashboard Pro - Ventes 2019"

# ====== Styles ======
CARD_STYLE = {
    'backgroundColor': '#1f2c56',
    'color': 'white',
    'padding': '20px',
    'borderRadius': '10px',
    'textAlign': 'center',
    'boxShadow': '0 4px 10px rgba(0,0,0,0.3)'
}

GRAPH_STYLE = {
    'backgroundColor': '#1f2c56',
    'borderRadius': '10px',
    'padding': '10px',
    'boxShadow': '0 4px 10px rgba(0,0,0,0.3)'
}

# ====== Layout ======
app.layout = html.Div(style={'backgroundColor': '#101935', 'fontFamily': 'Arial', 'color': 'white'}, children=[

    # ===== Barre latérale =====
    html.Div([
        html.H2("🛍️ Dashboard Ventes", style={'textAlign': 'center', 'color': '#61dafb'}),
        html.Hr(),

        html.Label("Filtrer par mois :"),
        dcc.Dropdown(
            id='month-dropdown',
            options=[{'label': m, 'value': m} for m in sorted(df['Month'].unique())],
            value='April',
            clearable=False,
            style={'color': 'black', 'marginBottom': '20px'}
        ),

        html.Label("Filtrer par ville :"),
        dcc.Dropdown(
            id='city-dropdown',
            options=[{'label': c, 'value': c} for c in sorted(df['City'].unique())],
            value=None,
            placeholder="Toutes les villes",
            multi=True,
            style={'color': 'black', 'marginBottom': '20px'}
        ),

        html.Label("Filtrer par produit :"),
        dcc.Dropdown(
            id='product-dropdown',
            options=[{'label': p, 'value': p} for p in sorted(df['Product'].unique())],
            value=None,
            placeholder="Tous les produits",
            multi=True,
            style={'color': 'black', 'marginBottom': '20px'}
        ),

    ], style={
        'width': '18%',
        'display': 'inline-block',
        'verticalAlign': 'top',
        'padding': '20px',
        'backgroundColor': '#162447',
        'height': '100vh',
        'position': 'fixed'
    }),

    # ===== Contenu principal =====
    html.Div(style={'marginLeft': '20%', 'padding': '20px'}, children=[

        html.H1("📊 Tableau de bord des ventes 2019", style={'textAlign': 'center', 'color': '#61dafb'}),

        # ===== Cartes KPI =====
        html.Div([
            html.Div(id='total-sales', style=CARD_STYLE),
            html.Div(id='total-orders', style=CARD_STYLE),
            html.Div(id='total-products', style=CARD_STYLE)
        ], style={'display': 'flex', 'justifyContent': 'space-around', 'marginTop': '30px'}),

        html.Br(),

        # ===== Graphiques =====
        html.Div([
            html.Div(dcc.Graph(id='sales-by-city'), style={'width': '48%', 'display': 'inline-block', **GRAPH_STYLE}),
            html.Div(dcc.Graph(id='top-products'), style={'width': '48%', 'display': 'inline-block', **GRAPH_STYLE})
        ], style={'display': 'flex', 'justifyContent': 'space-between', 'marginTop': '30px'}),

        html.Br(),

        # ===== Tableau =====
        html.Div([
            html.H3("📋 Données détaillées", style={'textAlign': 'center', 'color': '#61dafb'}),
            dash_table.DataTable(
                id='data-table',
                columns=[{"name": i, "id": i} for i in df.columns],
                page_size=10,
                style_table={'overflowX': 'auto', 'backgroundColor': '#162447'},
                style_cell={'textAlign': 'left', 'padding': '6px', 'color': 'white'},
                style_header={'backgroundColor': '#1f4068', 'color': 'white', 'fontWeight': 'bold'}
            )
        ], style={'marginTop': '40px'})
    ])
])

# ====== Callbacks ======
@app.callback(
    [Output('sales-by-city', 'figure'),
     Output('top-products', 'figure'),
     Output('data-table', 'data'),
     Output('total-sales', 'children'),
     Output('total-orders', 'children'),
     Output('total-products', 'children')],
    [Input('month-dropdown', 'value'),
     Input('city-dropdown', 'value'),
     Input('product-dropdown', 'value')]
)
def update_dashboard(selected_month, selected_cities, selected_products):
    dff = df[df['Month'] == selected_month]

    # Filtre par ville
    if selected_cities and len(selected_cities) > 0:
        dff = dff[dff['City'].isin(selected_cities)]

    # Filtre par produit
    if selected_products and len(selected_products) > 0:
        dff = dff[dff['Product'].isin(selected_products)]

    # ===== KPI =====
    total_sales = f"💰 Total Ventes : {dff['Sales'].sum():,.0f} $"
    total_orders = f"🧾 Commandes : {len(dff):,}"
    total_products = f"📦 Produits vendus : {dff['Quantity Ordered'].sum():,}"

    # ===== Graphique 1 : ventes par ville =====
    city_sales = dff.groupby('City')['Sales'].sum().reset_index()
    fig_city = px.bar(city_sales, x='City', y='Sales', title=f"Ventes par ville ({selected_month})",
                      color='Sales', color_continuous_scale='Blues')
    fig_city.update_layout(
        paper_bgcolor='#1f2c56',
        plot_bgcolor='#1f2c56',
        font_color='white',
        title_x=0.5
    )

    # ===== Graphique 2 : top produits =====
    top_products = dff.groupby('Product')['Sales'].sum().nlargest(10).reset_index()
    fig_product = px.bar(top_products, x='Product', y='Sales', title=f"Top 10 Produits ({selected_month})",
                         color='Sales', color_continuous_scale='Tealgrn')
    fig_product.update_layout(
        paper_bgcolor='#1f2c56',
        plot_bgcolor='#1f2c56',
        font_color='white',
        title_x=0.5
    )

    return fig_city, fig_product, dff.to_dict('records'), total_sales, total_orders, total_products


# ====== Lancer le serveur ======
if __name__ == '__main__':
    app.run(debug=True)
