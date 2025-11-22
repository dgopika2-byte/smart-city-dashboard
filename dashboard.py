import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------
# 1. CONFIGURATION & SETUP
# -------------------------
st.set_page_config(
    page_title="Citizen Feedback Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------
# 2. CUSTOM CSS (NEON LOOK + RIGHTEOUS FONT)
# -------------------------
st.markdown("""
<style>
    /* 
       IMPORTS:
       1. Righteous (For the Main Title)
       2. Rajdhani (For body text)
       3. Orbitron (For Numbers and Chart Titles)
    */
    @import url('https://fonts.googleapis.com/css2?family=Righteous&family=Rajdhani:wght@400;600&family=Orbitron:wght@400;700&display=swap');

    /* Main Background */
    .stApp {
        background-color: #050505;
        color: white;
        font-family: 'Rajdhani', sans-serif;
    }

    /* --- MAIN HEADING (RIGHTEOUS FONT) --- */
    h1 {
        font-family: 'Righteous', sans-serif; 
        text-align: center;
        text-transform: uppercase;
        font-size: 56px; 
        letter-spacing: 2px;
        color: #FFFFFF;
        /* Medium Neon Glow - Clean and not too bright */
        text-shadow: 0 0 15px #00FFFF; 
        margin-bottom: -10px;
    }

    /* Sub-headings and KPI Numbers */
    h2, h3, .kpi-value {
        font-family: 'Orbitron', sans-serif;
        text-align: center;
        text-transform: uppercase;
    }
    
    /* Layout Adjustments */
    div[data-testid="column"] {
        background-color: rgba(255, 255, 255, 0.0);
    }

    /* KPI Cards Styling */
    .kpi-card {
        background-color: #0b0c10;
        border: 1px solid #1f2833;
        border-radius: 10px;
        padding: 20px;
        text-align: left;
        box-shadow: 0 0 5px rgba(0, 255, 255, 0.2);
        margin-bottom: 20px;
        height: 140px;
    }

    .kpi-title {
        font-size: 12px;
        color: #c5c6c7;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .kpi-value {
        font-size: 36px;
        font-weight: bold;
    }

    /* Neon Colors */
    .neon-cyan { color: #00FFFF; text-shadow: 0 0 15px #00FFFF; border-bottom: 2px solid #00FFFF; }
    .neon-green { color: #00FF88; text-shadow: 0 0 15px #00FF88; border-bottom: 2px solid #00FF88; }
    .neon-red { color: #FF0055; text-shadow: 0 0 15px #FF0055; border-bottom: 2px solid #FF0055; }
    .neon-purple { color: #BC13FE; text-shadow: 0 0 15px #BC13FE; border-bottom: 2px solid #BC13FE; }

    /* Chart Containers */
    .chart-container {
        background-color: #0b0c10;
        border: 1px solid #2c3e50;
        border-radius: 10px;
        padding: 10px;
        box-shadow: 0 0 10px rgba(0,0,0,0.5);
    }
    
</style>
""", unsafe_allow_html=True)

# -------------------------
# 3. DATA LOADING
# -------------------------
@st.cache_data
def load_data():
    # YOUR FILE PATH
    # Now we just use the file name, because it's in the same folder!
    file_path = "smart_city_feedback_dataset.xlsx"
    try:
        df = pd.read_excel(file_path)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    except FileNotFoundError:
        st.error(f"File not found at: {file_path}. Please check the path.")
        return pd.DataFrame()
    except PermissionError:
        st.error("Permission Denied: Please CLOSE the Excel file and try again.")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.stop()

# -------------------------
# 4. DATA PROCESSING
# -------------------------

# KPI Math
total_reports = len(df)
avg_satisfaction = round(df['Satisfaction_Rating'].mean(), 1)
critical_issues_count = len(df[df['Satisfaction_Rating'] <= 2])
top_priority = df['Issue_Type'].mode()[0] if not df.empty else "N/A"

# Chart Data preparation
dept_counts = df['Department'].value_counts().reset_index()
dept_counts.columns = ['Department', 'Count']

zone_counts = df['City_Zone'].value_counts().reset_index()
zone_counts.columns = ['City_Zone', 'Count']

trend_data = df.groupby('Date')['Satisfaction_Rating'].mean().reset_index()
trend_data = trend_data.sort_values('Date')

issue_counts = df['Issue_Type'].value_counts().reset_index()
issue_counts.columns = ['Issue_Type', 'Count']

# -------------------------
# 5. VISUALIZATION LAYOUT
# -------------------------

# Title
st.markdown("<h1>CITIZEN FEEDBACK DASHBOARD</h1>", unsafe_allow_html=True)
st.markdown("<h5 style='text-align: center; color: #0088aa; font-family: Rajdhani; margin-top: -10px;'>LIVE ANALYTIC FEED</h5>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# --- KPI ROW ---
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""<div class="kpi-card neon-cyan"><div class="kpi-title">TOTAL REPORTS</div><div class="kpi-value">{total_reports}</div></div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""<div class="kpi-card neon-green"><div class="kpi-title">AVG SATISFACTION</div><div class="kpi-value">{avg_satisfaction}</div></div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""<div class="kpi-card neon-red"><div class="kpi-title">CRITICAL ISSUES</div><div class="kpi-value">{critical_issues_count}</div></div>""", unsafe_allow_html=True)
with c4:
    st.markdown(f"""<div class="kpi-card neon-purple"><div class="kpi-title">TOP PRIORITY</div><div class="kpi-value" style="font-size:24px; margin-top:10px;">{top_priority}</div></div>""", unsafe_allow_html=True)

# --- CHART HELPER FUNCTION ---
def apply_dark_theme(fig):
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white', family="Rajdhani"),
        margin=dict(l=20, r=20, t=40, b=20),
    )
    fig.update_xaxes(showgrid=False, color='#c5c6c7')
    fig.update_yaxes(showgrid=True, gridcolor='#333', color='#c5c6c7')
    return fig

# --- MIDDLE ROW ---
col_mid_left, col_mid_right = st.columns(2)

with col_mid_left:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    fig_dept = px.bar(dept_counts, x='Department', y='Count', title="ISSUES BY DEPARTMENT")
    fig_dept.update_traces(marker_color='#00FFFF')
    fig_dept = apply_dark_theme(fig_dept)
    fig_dept.update_layout(title_font=dict(family="Orbitron", size=14))
    st.plotly_chart(fig_dept, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_mid_right:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    color_map = {'West Zone': '#00FF88', 'East Zone': '#FF0055', 'South Zone': '#BC13FE', 'Central Zone': '#FFFF00', 'North Zone': '#00FFFF'}
    fig_zone = px.pie(zone_counts, values='Count', names='City_Zone', hole=0.5, title="ZONE DISTRIBUTION", color='City_Zone', color_discrete_map=color_map)
    fig_zone.update_traces(textinfo='none')
    fig_zone = apply_dark_theme(fig_zone)
    fig_zone.update_layout(title_font=dict(family="Orbitron", size=14))
    st.plotly_chart(fig_zone, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- BOTTOM ROW ---
col_bot_left, col_bot_right = st.columns(2)

with col_bot_left:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    fig_trend = px.line(trend_data, x='Date', y='Satisfaction_Rating', title="SATISFACTION TREND", markers=True)
    fig_trend.update_traces(line_color='#00FF88', marker=dict(size=8, color='#00FF88'))
    fig_trend = apply_dark_theme(fig_trend)
    fig_trend.update_layout(title_font=dict(family="Orbitron", size=14))
    fig_trend.update_xaxes(showgrid=True, gridcolor='#1f2833')
    st.plotly_chart(fig_trend, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_bot_right:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    fig_issue = px.bar(issue_counts, x='Issue_Type', y='Count', title="ISSUE TYPES")
    fig_issue.update_traces(marker_color='#BC13FE')
    fig_issue = apply_dark_theme(fig_issue)
    fig_issue.update_layout(title_font=dict(family="Orbitron", size=14))
    st.plotly_chart(fig_issue, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)