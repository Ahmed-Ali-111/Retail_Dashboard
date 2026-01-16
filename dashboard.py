import streamlit as st
import pandas as pd
import plotly.express as px 

# ===============================
# Page Config
# ===============================
st.set_page_config(
    page_title="Retail Dashboard",
    layout="wide"
)

# ***************************************


import plotly.io as pio

# 🎨 Extended Warm Palette
extended_warm_palette = [
    "#EB9216", "#6A6A6A", "#999999", "#B0B0B0",
    "#C4C4C4", "#D8D8D8", "#E6E6E6", "#FAFAFA",
    "#FF9A23", "#FF8D0C", "#E67E0B", "#CC700A",
    "#FFC16A", "#FFD083", "#FFE0A3", "#FFECC0",
    "#D49B6E", "#BF8A63", "#A97957", "#94684C",
    "#7F5841", "#505050", "#7A7A7A", "#AFAFAF"
]

# 🧩 إنشاء قالب داكن مخصص
pio.templates["custom_warm_elegant_dark"] = pio.templates["plotly_dark"]

tpl = pio.templates["custom_warm_elegant_dark"]

# 🎯 ألوان الرسومات
tpl.layout.colorway = extended_warm_palette

# 🎯 خلفية موحدة (نفس لون Dashboard)
bg_color = "#232425"

tpl.layout.paper_bgcolor = bg_color
tpl.layout.plot_bgcolor = bg_color

# 🎯 تحسين الخطوط
tpl.layout.font.color = "#E6E6E6"
tpl.layout.title.font.size = 16
tpl.layout.font.size = 13

# 🎯 تفعيل القالب
pio.templates.default = "custom_warm_elegant_dark"





st.sidebar.markdown("""
<style>
.sidebar-footer {
    position: fixed;
    bottom: 10px;
    left: 30px;
    font-size: 12px;
    color: #6c757d;
}
.sidebar-footer a {
    color: #EB9216;
    text-decoration: none;
    font-weight: bold;
}
.sidebar-footer a:hover {
    text-decoration: underline;
}
</style>

<div class="sidebar-footer">
    Dashboard by<br>
    <a href="https://www.linkedin.com/in/ahmed-elsagan-2330a3247" target="_blank">
        Ahmed Elsagan
    </a>
</div>
""", unsafe_allow_html=True)






# ===============================
# Custom CSS
# ===============================
st.markdown("""
<style>

/* ====== Sidebar ====== */
section[data-testid="stSidebar"] {
    background-color: #232425;
}
section[data-testid="stSidebar"] * {
    color: white;
}

/* ====== Page spacing ====== */
.block-container {
    padding-top: 1rem !important;
}

/* ====== Title ====== */
h1 {
    margin-top: 0 !important;
    font-size: 2rem !important;
}
div[data-testid="stCaption"] {
    margin-top: -6px;
}

/* ====== Sidebar Buttons (fixed size like KPI cards) ====== */
div.stButton > button {
    width: 100% !important;          /* العرض كامل */
    height: 60px !important;         /* ارتفاع ثابت */
    background-color: #232425;
    color: white;
    border-radius: 16px;             /* زي الـ KPI cards */
    border: none;
    display: flex;
    align-items: center;             /* محاذاة عمودية للنص */
    justify-content: center;         /* محاذاة أفقية للنص */
    font-size: 16px;
    font-weight: 600;
    padding-left: 14px;
    box-shadow:
        0px 4px 8px rgba(200,200,200,0.25),
        inset 0px 1px 0px rgba(255,255,255,0.08);
    transition: all 0.2s ease-in-out;
    white-space: nowrap;             /* يمنع كسر النص */
    text-overflow: ellipsis;         /* يظهر ... إذا النص طويل */
    overflow: hidden;
}
div.stButton > button:hover {
    background-color: #EB9216;
    transform: translateY(-2px);
}

/* ====== KPI Cards ====== */
.kpi-card {
    background-color: #232425;
    padding: 22px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 6px 18px rgba(0,0,0,0.35);
    transition: transform 0.2s ease-in-out;
}
.kpi-card:hover {
    transform: translateY(-4px);
}
.kpi-title {
    color: #EB9216;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 6px;
    text-transform: uppercase;
}
.kpi-value {
    color: white;
    font-size: 30px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ===============================
# Load Data
# ===============================
df_sales = pd.read_csv("retail_sales_cleaned.csv")
df_rfm = pd.read_csv("rfm_segmentation.csv")

df_rfm_small = df_rfm[['customer_id', 'Segment']]

# merge
df_merged = df_sales.merge(
    df_rfm_small,
    on='customer_id',
    how='left'
)

# ===============================
# Session State
# ===============================
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ===============================
# Sidebar Navigation
# ===============================
st.sidebar.markdown("## 📊 Retail Dashboard")
st.sidebar.markdown("---")

def nav_button(icon, label, page_name):
    col_icon, col_btn = st.sidebar.columns([1, 9])
    with col_icon:
        st.markdown(
            f"<div style='font-size:20px; line-height:60px; text-align:center'>{icon}</div>",
            unsafe_allow_html=True
        )
    with col_btn:
        if st.button(label):
            st.session_state.page = page_name

# ====== Sidebar Buttons ======
nav_button("🏠", "Home Screen", "Home")
nav_button("📌", "Executive Overview", "Executive Overview")
nav_button("👥", "Customer Insights", "Customer Insights")
nav_button("📈", "Sales & Seasonality", "Sales & Seasonality")
nav_button("🛒", "Product Performance", "Product Performance")
nav_button("💳", "Channel Analysis", "Channel Analysis")

# ===============================
# Pages
# ===============================
def home_page():
    st.title("🏬 Retail Analytics Dashboard")
    st.caption("Interactive dashboard for retail sales & performance insights")
    col1, col2, col3 = st.columns([1, 5, 1])
    with col2:
        st.image("picture3.PNG", use_container_width=True)

def executive_overview():
    st.title("📌 Executive Overview")
    st.caption("High-level KPIs & business performance")


    col8 , col9 = st.columns(2)

    with col8 :
        
        year = st.multiselect('Select Year' , options=df_merged['year'].unique())
        
    with col9 :
        
        quarter = st.multiselect('Select Quarter' , options=df_merged['quarter'].unique())
    
    
    if not year:   
        year = df_merged['year'].unique()

    if not quarter:  
        quarter = df_merged['quarter'].unique()
        
    data1 = df_merged[ (df_merged['year'].isin(year)) & (df_merged['quarter'].isin(quarter)) ] 
         



    
    def format_currency(x):
        if x >= 1_000_000:
            return f"{x/1_000_000:.1f} M"
        elif x >= 1_000:
            return f"{x/1_000:.1f} K"
        else:
            return f"{x:.0f}"

    total_revenue = data1["total_spent"].sum()
    total_profit = data1["profit"].sum()
    profit_margin = (total_profit / total_revenue) * 100
    total_transactions = data1["transaction_id"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Revenue</div>
            <div class="kpi-value">{format_currency(total_revenue)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Profit</div>
            <div class="kpi-value">{format_currency(total_profit)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Profit Margin</div>
            <div class="kpi-value">{profit_margin:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Transactions</div>
            <div class="kpi-value">{total_transactions:,}</div>
        </div>
        """, unsafe_allow_html=True)

    col5 , col6 , col7 = st.columns(3)


    with col5 :


        cat_perf = (data1.groupby('category', as_index=False).agg(Revenue=('total_spent', 'sum'),Profit=('profit', 'sum')).sort_values('Revenue', ascending=False))
        cat_perf = cat_perf.head(5)
        
        cat_perf_long = cat_perf.melt(id_vars='category',
            value_vars=['Revenue', 'Profit'],
            var_name='Metric',
            value_name='Amount'
        )
        
        
        fig = px.bar(cat_perf_long,x='category',y='Amount',color='Metric', barmode='group',title='Revenue vs Profit by Category', text_auto='.0f')
        
        fig.update_traces(textposition='outside')
        fig.update_xaxes(title='', showgrid=False)
        fig.update_yaxes(title='Amount', showgrid=True)
        fig.update_layout(  height=500 ,  width = 700,legend_title_text='')
        
        st.plotly_chart(fig, use_container_width=False)
        

    with col6 : 
        channel_rev = ( data1.groupby('location')['total_spent'].sum() .reset_index() .sort_values(by='total_spent', ascending=False))
 
        fig = px.bar( channel_rev,x='location',y='total_spent',color='location',text='total_spent',title='Online vs In-Store Revenue')
        fig.update_layout(height=500 ,  width = 350 )
        fig.update_traces(textposition='inside')
        fig.update_xaxes(title_text='Sales Channel' ,  showgrid=False)
        fig.update_yaxes(title_text='Total Revenue', showgrid=True)
        fig.update_traces(textposition='outside')
        
        st.plotly_chart(fig, use_container_width=False)

    
    with col7 :
       fig =  px.pie( data1 ,names='Segment',title='Customer Segments Overview')
       fig.update_layout(height=500 , width = 350 )
       st.plotly_chart(fig, use_container_width=False)


    
    pvt_month = data1.groupby(['month'])['total_spent'].sum().reset_index()
    fig = px.line(pvt_month , x='month', y='total_spent' , title = 'Monthly Revenue Trend'  )
    fig.update_yaxes(showgrid=True , showticklabels=True , title_text='Total Revenue')
    fig.update_xaxes( showgrid=False , title_text='' )
    st.plotly_chart(fig)





def customer_insights():
    st.title("👥 Customer Insights")
    st.caption("Customer behavior & segmentation")


    col8 , col9 = st.columns(2)

    with col8 :
        
        year = st.multiselect('Select Year' , options=df_merged['year'].unique())
        
    with col9 :
        
        quarter = st.multiselect('Select Quarter' , options=df_merged['quarter'].unique())
    
    
    if not year:   
        year = df_merged['year'].unique()

    if not quarter:  
        quarter = df_merged['quarter'].unique()
        
    data = df_merged[ (df_merged['year'].isin(year)) & (df_merged['quarter'].isin(quarter)) ] 
         



    
    def format_currency(x):
        if x >= 1_000_000:
            return f"{x/1_000_000:.1f} M"
        elif x >= 1_000:
            return f"{x/1_000:.1f} K"
        else:
            return f"{x:.0f}"

    
    total_customers = data['customer_id'].nunique()
    vip_customers = data[data['Segment']=='Champions']['customer_id'].nunique()
    avg_revenue_per_customer = data['total_spent'].sum() / total_customers if total_customers else 0
    repeat_customers = data[data.duplicated('customer_id', keep=False)]['customer_id'].nunique()
    repeat_rate = (repeat_customers / total_customers * 100) if total_customers else 0

    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Customers</div>
            <div class="kpi-value">{total_customers:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">VIP Customers</div>
            <div class="kpi-value">{vip_customers:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Revenue / Customer</div>
            <div class="kpi-value">{format_currency(avg_revenue_per_customer)}</div>
        </div>
        """, unsafe_allow_html=True)



    

    col4 , col5 = st.columns(2)


    with col4 :

        
       fig =  px.pie( data ,names='Segment',title='Customer Segments Overview' , hole = 0.5)
       fig.update_layout(height=450 , width = 400 )
       st.plotly_chart(fig, use_container_width=True)
        
        

    with col5 :
        
        fig = px.treemap( data,
        path=['Segment'],
        values='total_spent',
        title='Revenue per RFM Segment',
        custom_data=['total_spent']  )
    
        fig.update_traces(texttemplate="%{label}<br>%{customdata[0]:,.0f}",textposition="middle center")
        fig.update_layout(height=450 , width=500 )
        
        st.plotly_chart(fig, use_container_width=True)
        



    col6 , col7 = st.columns(2)
    

    with col6 : 
        
        pvt_pf = (data.groupby('Segment').agg(total_transactions=('transaction_id', 'nunique'),total_customers=('customer_id', 'nunique')).reset_index())
    
        pvt_pf['purchase_frequency'] = ( pvt_pf['total_transactions'] / pvt_pf['total_customers'])
        pvt_pf = pvt_pf.sort_values(by='purchase_frequency', ascending=True).reset_index(drop=True)


        fig = px.bar(pvt_pf,y='Segment',x='purchase_frequency', text=pvt_pf['purchase_frequency'].round(2),title='Purchase Frequency by Customer Segment')
        fig.update_xaxes(title='Avg Purchases per Customer',showgrid=True)
        fig.update_yaxes( title='',showgrid=False)
    
    
        st.plotly_chart(fig, use_container_width=True)


    with col7 : 
        
        pvt_cust_spent = data.groupby(['customer_id'])['total_spent'].sum().reset_index().sort_values(by='total_spent' , ascending = True).head(5)
        
        fig = px.histogram(data_frame = pvt_cust_spent , y = 'customer_id' , x = 'total_spent' , text_auto = '.0f' , title = 'Total Spent by Customers' )
        
        fig.update_xaxes(title='Total Spent', showgrid=True)
        fig.update_yaxes(title='', showgrid=False)
        
        st.plotly_chart(fig, use_container_width=True)
    



        




def sales_seasonality():

    
    st.title("📈 Sales & Seasonality")
    st.caption("Trends across time & seasons")

    col1 , col2 = st.columns(2)

    with col1 :
        
        year = st.multiselect('Select Year' , options=df_merged['year'].unique())
        
    with col2 :
        
        quarter = st.multiselect('Select Quarter' , options=df_merged['quarter'].unique())
    
    
    if not year:   
        year = df_merged['year'].unique()

    if not quarter:  
        quarter = df_merged['quarter'].unique()
        
    data = df_merged[ (df_merged['year'].isin(year)) & (df_merged['quarter'].isin(quarter)) ] 



    def format_currency(x):
        if x >= 1_000_000:
            return f"{x/1_000_000:.1f} M"
        elif x >= 1_000:
            return f"{x/1_000:.1f} K"
        else:
            return f"{x:.0f}"

    
    # ===== Sales KPIs Calculations =====
    total_revenue = data['total_spent'].sum()
    

        
    # Monthly Revenue
    monthly_rev = (
        data
        .groupby('month_year')['total_spent']
        .sum()
        .reset_index()
        .sort_values('month_year')
    )
    
    # MoM Growth %
    monthly_rev['mom_growth'] = monthly_rev['total_spent'].pct_change() * 100
    mom_growth = monthly_rev['mom_growth'].iloc[-1]
    
    # Best Performing Month
    best_month_row = monthly_rev.loc[
        monthly_rev['total_spent'].idxmax()
    ]
    
    best_month = str(best_month_row['month_year'])


    
    
    # ===== KPIs Layout =====
    col3, col4, col5 = st.columns(3)
    
    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Revenue</div>
            <div class="kpi-value">{format_currency(total_revenue)}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">MoM Growth</div>
            <div class="kpi-value">{mom_growth:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Best Month</div>
            <div class="kpi-value">{best_month}</div>
        </div>
        """, unsafe_allow_html=True)

    
    
    pvt_month = data.groupby(['month'])['total_spent'].sum().reset_index()
    fig = px.line(pvt_month , x='month', y='total_spent' , title = 'Monthly Revenue Trend'  )
    fig.update_yaxes(showgrid=True , showticklabels=True , title_text='Total Revenue')
    fig.update_xaxes( showgrid=False , title_text='' )
    st.plotly_chart(fig)

    
#****************************

    
    monthly = data.groupby(['year', 'month'], as_index=False)['total_spent'].sum()
    pvt_yoy = monthly.pivot(index='month', columns='year', values='total_spent')
    # Remove year 2025 column if exists
    pvt_yoy_clean = pvt_yoy.drop(columns=[2025,2022], errors="ignore")
    
    fig = px.line(pvt_yoy_clean , x=pvt_yoy_clean.index , y=pvt_yoy_clean.columns , markers=True ,  title = 'Year-over-Year Sales (YOY)'  )
    fig.update_xaxes(title="Month" , showgrid=False)
    fig.update_yaxes(title="Total Revenue", showgrid=True)
    fig.update_traces(texttemplate="%{y:.0f}", textposition="top center")
    
    st.plotly_chart(fig, use_container_width=True)


#///////////////////////////////////////////

    
    col6, col7= st.columns(2)


    with col6:
                
        heatmap_data = (
            data
            .groupby(['year', 'quarter'])['total_spent']
            .sum()
            .reset_index()
        )
        
        heatmap_data['year'] = heatmap_data['year'].astype(str)
        
        fig = px.density_heatmap(
            heatmap_data,
            x='quarter',
            y='year',
            z='total_spent',
            color_continuous_scale='Oranges',
            title='Quarterly Revenue Heatmap (Year × Quarter)',
            text_auto=True
        )
        
        fig.update_layout(xaxis_title='', yaxis_title='')
        fig.update_coloraxes(colorbar_title='Total Revenue')
        
        st.plotly_chart(fig, use_container_width=True)



    with col7:

        pvt_day_name = data.groupby(['day_name', 'is_weekend'])['total_spent'].sum().reset_index()
 
        fig = px.histogram(pvt_day_name , y='day_name', x='total_spent' , color='is_weekend',text_auto='.2f' , title = 'Revenue by Day of Week'   )
        fig.update_yaxes(showgrid=True , showticklabels=True , title_text='')
        fig.update_xaxes( showgrid=False , title_text='Total Revenue' )
        fig.update_layout(height=500 )
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)

     







    
def product_performance():
    st.title("🛒 Product Performance")
    st.caption("Top products & categories")


    col9 , col10 = st.columns(2)

    with col9 :
        
        year = st.multiselect('Select Year' , options=df_merged['year'].unique())
        
    with col10 :
        
        quarter = st.multiselect('Select Quarter' , options=df_merged['quarter'].unique())
    
    
    if not year:   
        year = df_merged['year'].unique()

    if not quarter:  
        quarter = df_merged['quarter'].unique()
        
    data = df_merged[ (df_merged['year'].isin(year)) & (df_merged['quarter'].isin(quarter)) ] 



    
    # =======================
    # KPIs Calculations
    # =======================
    def format_currency(x):
        if x >= 1_000_000:
            return f"{x/1_000_000:.1f} M"
        elif x >= 1_000:
            return f"{x/1_000:.1f} K"
        else:
            return f"{x:.0f}"

    # Total revenue per category
    revenue_by_category = data.groupby('category')['total_spent'].sum().reset_index()
    top_category = revenue_by_category.sort_values('total_spent', ascending=False).iloc[0]

    # Top product
    revenue_by_product = data.groupby('item')['total_spent'].sum().reset_index()
    top_product = revenue_by_product.sort_values('total_spent', ascending=False).iloc[0]

    # Total products sold
    total_products_sold = data['quantity'].sum()

    # Avg revenue per product
    avg_revenue_per_product = data['total_spent'].sum() / total_products_sold if total_products_sold else 0

    # =======================
    # KPIs Layout
    # =======================
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Top Category Revenue</div>
            <div class="kpi-value">{top_category['category']} ({format_currency(top_category['total_spent'])})</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Top Product Revenue</div>
            <div class="kpi-value">{top_product['item']} ({format_currency(top_product['total_spent'])})</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Products Sold</div>
            <div class="kpi-value">{total_products_sold:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Revenue / Product</div>
            <div class="kpi-value">{format_currency(avg_revenue_per_product)}</div>
        </div>
        """, unsafe_allow_html=True)

    # =======================
    # Visuals Layout
    # =======================

    
    col5, col6 = st.columns(2)

    with col5:
        pvt_cat = data.groupby('category')['total_spent'].sum().reset_index().sort_values(by='total_spent', ascending=False)
        
        fig = px.histogram( pvt_cat,x='category',y='total_spent',text_auto=True,title='Revenue by Category') 
        fig.update_traces(textposition='outside')
        fig.update_xaxes(title_text='' ,showgrid=False)
        fig.update_yaxes(title_text='Revenue', showgrid=True)
        fig.update_layout(height=600)
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)

    with col6:
        pvt_prod = data.groupby(['category','item'])['total_spent'].sum().reset_index().sort_values(by='total_spent', ascending=True).head(10)
        fig = px.bar(pvt_prod, y='item',x='total_spent', text='total_spent',title='Top Selling Products')
         
        fig.update_traces(textposition='outside')
        fig.update_xaxes(title_text='Revenue', tickangle=45 ,showgrid=True)
        fig.update_yaxes(title_text='', showgrid=False)
        fig.update_layout(height=600 )
    
        st.plotly_chart(fig, use_container_width=True)
        


    col7, col8 = st.columns(2)

    
    with col7:
        
        cat_perf = (data.groupby('category', as_index=False).agg(Revenue=('total_spent', 'sum'),Profit=('profit', 'sum')).sort_values('Revenue', ascending=False))
        cat_perf = cat_perf.head(5)
        
        cat_perf_long = cat_perf.melt(id_vars='category',
            value_vars=['Revenue', 'Profit'],
            var_name='Metric',
            value_name='Amount'
        )
        
        
        fig = px.bar(cat_perf_long,x='category',y='Amount',color='Metric', barmode='group',title='Revenue vs Profit by Category', text_auto='.0f')
        
        fig.update_traces(textposition='outside')
        fig.update_xaxes(title='', showgrid=False)
        fig.update_yaxes(title='Amount', showgrid=True)
        fig.update_layout(  height=550 ,  width = 700,legend_title_text='')
        
        st.plotly_chart(fig, use_container_width=False)

    with col8:

        
        top_products_treemap = data.sort_values('total_spent', ascending=False).head(20)
        fig = px.treemap(
            top_products_treemap,
            path=['item'],
            values='total_spent',
            title='Top Products Contribution'
        )
        fig.update_layout(height=550 )
        
        st.plotly_chart(fig, use_container_width=True)



#/////////////////////////////////////////////////////////////////////////////



def channel_analysis():
    st.title("💳 Channel Analysis")
    st.caption("Payment & sales channels")


    col7 , col8 = st.columns(2)

    with col7 :
        
        year = st.multiselect('Select Year' , options=df_merged['year'].unique())
        
    with col8 :
        
        quarter = st.multiselect('Select Quarter' , options=df_merged['quarter'].unique())
    
    
    if not year:   
        year = df_merged['year'].unique()

    if not quarter:  
        quarter = df_merged['quarter'].unique()
        
    data = df_merged[ (df_merged['year'].isin(year)) & (df_merged['quarter'].isin(quarter)) ] 


    # =======================
    # KPIs Calculations
    # =======================
    def format_currency(x):
        if x >= 1_000_000:
            return f"{x/1_000_000:.1f} M"
        elif x >= 1_000:
            return f"{x/1_000:.1f} K"
        else:
            return f"{x:.0f}"

    total_revenue = data['total_spent'].sum()
    online_revenue = data[data['location']=='Online']['total_spent'].sum()
    instore_revenue = data[data['location']=='In-store']['total_spent'].sum()
    transactions_by_channel = data.groupby('location')['transaction_id'].nunique()

    # =======================
    # KPIs Layout
    # =======================
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Revenue</div>
            <div class="kpi-value">{format_currency(total_revenue)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Online Revenue</div>
            <div class="kpi-value">{format_currency(online_revenue)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">In-Store Revenue</div>
            <div class="kpi-value">{format_currency(instore_revenue)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Transactions per Channel</div>
            <div class="kpi-value">
                <table style="width:100%; text-align:center;">
                    <tr>
                        <td>Online</td>
                        <td>In-Store</td>
                    </tr>
                    <tr>
                        <td>{transactions_by_channel.get('Online',0):,}</td>
                        <td>{transactions_by_channel.get('In-store',0):,}</td>
                    </tr>
                </table>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # =======================
    # Visuals Layout
    # =======================
    col5, col6 = st.columns(2)

 
    with col5:
        rev_by_channel = data.groupby('location')['total_spent'].sum().reset_index()
        fig1 = px.bar(
            rev_by_channel,
            x='location',
            y='total_spent',
            text='total_spent',
            title='Revenue by Channel'
        )
        fig1.update_traces(texttemplate='%{y:.0f}', textposition='inside')
        fig1.update_layout(height=400, width=500)
        st.plotly_chart(fig1, use_container_width=True)



    with col6:
        trans_by_channel = data.groupby('location')['transaction_id'].nunique().reset_index()
        fig2 = px.bar(
            trans_by_channel,
            x='location',
            y='transaction_id',
            text='transaction_id',
            title='Transactions by Channel'
        )
        fig2.update_traces(texttemplate='%{y:.0f}', textposition='inside')
        fig2.update_layout(height=400, width=500)
        st.plotly_chart(fig2, use_container_width=True)



    trend = (data.groupby(['year', 'month', 'location'])['total_spent'].sum().reset_index() )
    trend['date'] = pd.to_datetime(trend['year'].astype(str) + '-' + trend['month'].astype(str) + '-01')     
    
    fig = px.line( trend, x='date',y='total_spent',color='location',markers=True, title='Channel Performance Trend (Online vs In-Store)')
    
    fig.update_xaxes(title='Date')
    fig.update_yaxes(title='Revenue')
    st.plotly_chart(fig, use_container_width=True)




# ===============================
# Routing
# ===============================
if st.session_state.page == "Home":
    home_page()
elif st.session_state.page == "Executive Overview":
    executive_overview()
elif st.session_state.page == "Customer Insights":
    customer_insights()
elif st.session_state.page == "Sales & Seasonality":
    sales_seasonality()
elif st.session_state.page == "Product Performance":
    product_performance()
elif st.session_state.page == "Channel Analysis":
    channel_analysis()
