from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import os

np.random.seed(42)
n_customers = 300
n_products = 12
start_date = datetime(2024, 1, 1)
days = 600

customer_ids = [f"C{1000+i}" for i in range(n_customers)]
customer_segments = np.random.choice(['Consumer','Small Business','Enterprise'], size=n_customers, p=[0.6,0.3,0.1])
customer_region = np.random.choice(['North','South','East','West'], size=n_customers)

customers = pd.DataFrame({
    'customer_id': customer_ids,
    'segment': customer_segments,
    'region': customer_region,
    'signup_date': [start_date - pd.Timedelta(days=int(np.random.exponential(300))) for _ in range(n_customers)]
})

products = [f"P{i+1:02d}" for i in range(n_products)]
product_categories = np.random.choice(['Electronics','Office','Home','Outdoor'], size=n_products)

product_df = pd.DataFrame({
    'product_id': products,
    'category': product_categories,
    'price': np.round(np.random.uniform(10, 500, size=n_products),2)
})

rows = []
for day_offset in range(days):
    date = start_date + timedelta(days=day_offset)
    daily_tx = np.random.poisson(25)
    for _ in range(daily_tx):
        cust_idx = np.random.randint(0, n_customers)
        prod_idx = np.random.randint(0, n_products)
        qty = np.random.randint(1,6)
        price = product_df.loc[prod_idx,'price']
        amount = qty*price * (1 + np.random.normal(0,0.02))
        rows.append({
            'order_id': f"O{100000+len(rows)}",
            'date': date,
            'customer_id': customers.loc[cust_idx,'customer_id'],
            'segment': customers.loc[cust_idx,'segment'],
            'region': customers.loc[cust_idx,'region'],
            'product_id': product_df.loc[prod_idx,'product_id'],
            'category': product_df.loc[prod_idx,'category'],
            'price': price,
            'quantity': qty,
            'amount': round(amount,2)
        })

sales = pd.DataFrame(rows)
if not os.path.exists('data'):
    os.makedirs('data')
sales.to_csv('data/sales_data.csv', index=False)
print("Generated sample dataset at data/sales_data.csv")
try:
    from dash import Dash, html, dcc, Input, Output
    import plotly.express as px
    import plotly.graph_objects as go
except Exception as e:
    print("Missing required packages for Dash. Install with: pip install dash plotly pandas")
    raise

# read dataset
df = pd.read_csv('data/sales_data.csv', parse_dates=['date'])

app = Dash(__name__)
server = app.server

# layout
app.layout = html.Div(
    style={'fontFamily':'Arial, sans-serif','margin':'18px'},
    children=[
        html.H1('Interactive Sales Dashboard'),
        html.Div(
            children=[
                dcc.DatePickerRange(
                    id='date-range',
                    start_date=df['date'].min(),
                    end_date=df['date'].max()
                ),
                dcc.Dropdown(
                    id='category-filter',
                    options=[{'label':c,'value':c} for c in sorted(df['category'].unique())],
                    multi=True,
                    placeholder='Filter categories',
                    style={'width':'320px','marginLeft':'12px'}
                )
            ],
            style={'display':'flex','alignItems':'center','gap':'12px','marginBottom':'12px'}
        ),

        html.Div(
            children=[
                dcc.Graph(id='trend-chart'),
                dcc.Graph(id='category-area')
            ],
            style={'display':'grid','gridTemplateColumns':'1fr 1fr','gap':'18px'}
        ),

        html.Div(
            children=[
                dcc.Graph(id='segment-pie'),
                dcc.Graph(id='top-products')
            ],
            style={'display':'grid','gridTemplateColumns':'1fr 1fr','gap':'18px','marginTop':'12px'}
        ),

        html.Div(
            children=[
                dcc.Graph(id='rfm-scatter')
            ],
            style={'marginTop':'18px'}
        ),

        html.Div('Tip: Replace data/sales_data.csv with your file (columns: order_id,date,customer_id,segment,region,product_id,category,price,quantity,amount)')
    ]
)

# callbacks
@app.callback(
    Output('trend-chart','figure'),
    Output('category-area','figure'),
    Output('segment-pie','figure'),
    Output('top-products','figure'),
    Output('rfm-scatter','figure'),
    Input('date-range','start_date'),
    Input('date-range','end_date'),
    Input('category-filter','value')
)
def update_charts(start_date, end_date, categories):
    # Function body must be indented (fixed)
    dff = df.copy()
    if start_date:
        dff = dff[dff['date'] >= start_date]
    if end_date:
        dff = dff[dff['date'] <= end_date]
    if categories:
        dff = dff[dff['category'].isin(categories)]

    # trend
    daily = dff.groupby('date', as_index=False)['amount'].sum().rename(columns={'amount':'revenue'})
    daily['ma30'] = daily['revenue'].rolling(30, min_periods=1).mean()
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(x=daily['date'], y=daily['revenue'], mode='lines+markers', name='Daily Revenue'))
    fig_trend.add_trace(go.Scatter(x=daily['date'], y=daily['ma30'], mode='lines', name='30-day MA'))
    fig_trend.update_layout(title='Sales Trend', xaxis_title='Date', yaxis_title='Revenue')

    # category area
    cat_time = dff.groupby(['date','category'], as_index=False)['amount'].sum()
    if cat_time.empty:
        fig_cat_area = go.Figure()
        fig_cat_area.update_layout(title='Category Revenue Over Time (no data)')
    else:
        fig_cat_area = px.area(cat_time, x='date', y='amount', color='category', title='Category Revenue Over Time')

    # segment pie
    seg = dff.groupby('segment', as_index=False)['amount'].sum().rename(columns={'amount':'revenue'})
    if seg.empty:
        fig_seg = go.Figure()
        fig_seg.update_layout(title='Revenue by Segment (no data)')
    else:
        fig_seg = px.pie(seg, names='segment', values='revenue', title='Revenue by Segment')

    # top products
    prod_perf = dff.groupby(['product_id','category'], as_index=False)['amount'].sum().sort_values('amount', ascending=False)
    if prod_perf.empty:
        fig_prod = go.Figure()
        fig_prod.update_layout(title='Top Products (no data)')
    else:
        fig_prod = px.bar(prod_perf.head(10), x='product_id', y='amount', hover_data=['category'], title='Top Products')

    # rfm scatter
    if dff.empty:
        fig_rfm = go.Figure()
        fig_rfm.update_layout(title='Customer Recency vs Frequency (no data)')
    else:
        last_date = dff['date'].max()
        rfm = dff.groupby('customer_id').agg({
            'date': lambda x: (last_date - x.max()).days,
            'order_id': 'nunique',
            'amount': 'sum'
        }).reset_index().rename(columns={'date':'recency_days','order_id':'frequency','amount':'monetary'})
        fig_rfm = px.scatter(rfm, x='recency_days', y='frequency', size='monetary', hover_data=['customer_id'], title='Customer Recency vs Frequency')

    return fig_trend, fig_cat_area, fig_seg, fig_prod, fig_rfm
# ---------- Run App ----------
if __name__ == "__main__":
    app.run(debug=True, port=8050)

