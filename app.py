import streamlit as st
import pandas as pd
import base64
import psycopg2
from streamlit_image_carousel import image_carousel
from streamlit import session_state as ss

st.set_page_config(page_title="Umrah Hotels Dashboard", layout="wide")

if "stars" not in ss:
    ss.stars = []



DB_HOST="ep-broad-meadow-alsnwtg8-pooler.c-3.eu-central-1.aws.neon.tech"
DB_NAME="neondb"
DB_USER="neondb_owner"
DB_PASS="npg_zOF6RKJjM3GD"
DB_PORT=5432
conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: rgba(0, 0, 0, 0.6);  /* opacity */
    padding: 15px;
    border-radius: 30px;
}
</style>
""", unsafe_allow_html=True)

def run(query):
    return pd.read_sql(query,conn)

def space(n):
    for i in range(n):
        st.write("")
def get_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()
def encode_image(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

def background_image(img):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{img}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True)

# img = get_base64("bg.jpg")
img = get_base64("bg.jpg")
background_image(img)
space(3)

image_3 = [
    encode_image("3-2_1.jpg"),
    encode_image("3-3_1.jpg"),
    encode_image("3-1_1.jpg"),
]
image_4 = [
    encode_image("4-1_1.jpg"),
    encode_image("4-2_1.jpg"),
    encode_image("4-3_1.jpg"),
]
image_5 = [
    encode_image("5-1_1.jpg"),
    encode_image("5-2_1.jpg"),
    encode_image("5-3_1.jpg"),
]

df = run("select * from _gold.base_table;")
how_far = []
for i in df.dist_to_haram:
    if i > 2:
        how_far.append("more than 2km away")
    elif (i <= 2) and (i>1.2):
        how_far.append("less than 2km away")
    elif (i<= 1.2) and (i>0.6):
        how_far.append("less than 1.2km away")
    elif i <=0.6:
        how_far.append("quite close")
df["how_far"] = how_far
# st.dataframe(df.head(10))

# from pyecharts.charts import Bar
# from pyecharts import options as opts
# from pyecharts.globals import ThemeType

# @st.dialog("Cast your vote")
# def vote(item):
#     data1 = run("select * from _gold.base_table where days_ahead between 0 and 6;")
#     data2 = run("select * from _gold.base_table where days_ahead between 7 and 29;")
#     data3 = run("select * from _gold.base_table where days_ahead between 30 and 120;")
#     c1,c2,c3 = st.columns([1,1,2])
#     with c1:
#         stars = [3,4,5]
#         distance = ["more than 2km away","less than 2km away","less than 1.2km away","quite close"]
#         star = st.selectbox("Choose hotel class:",stars,width = "stretch")
#         dist = st.selectbox("Choose distance to Kaaba:",distance, width = "stretch")
#     with c2:
#         bar1 = (Bar(init_opts=opts.ItemStyleOpts(theme=ThemeType.DARK))
#                 .add_xaxis(data1.days_ahead.values.tolist())
#                 )







_,c,_ = st.columns([1,3,1])
with c:
    st.markdown("""
    <div style="
        background-color: rgba(0,0,0,.6);
        padding: 20px;
        border-radius: 10px;
    ">
        <h1 style='text-align: center;'>Umrah Stay Planner</h1><br><br><br>
        <p style="margin-left: 30px; font-size: 20px">🏨 Explore hotel prices and real-time availability for your Umrah journey in Makkah.</p>
        <p style="margin-left: 30px; font-size: 20px">🔧 Updated daily and enriched with insights to support your planning.</p>
    </div>
    """, unsafe_allow_html=True)

w7d_3 = run("select * from _gold.within_7_days where stars <= 3;")
w7d_4 = run("select * from _gold.within_7_days where stars = 4;")
w7d_5 = run("select * from _gold.within_7_days where stars = 5;")

w4w_3 = run("select * from _gold.within_4_weeks where stars <= 3;")
w4w_4 = run("select * from _gold.within_4_weeks where stars = 4;")
w4w_5 = run("select * from _gold.within_4_weeks where stars = 5;")

w4m_3 = run("select * from _gold.within_4_months where stars <= 3;")
w4m_4 = run("select * from _gold.within_4_months where stars = 4;")
w4m_5 = run("select * from _gold.within_4_months where stars = 5;")

_,c1,c2,c3,_ = st.columns ([.8,1,1,1,.8])
s1=5
s2=7
with c1:
    space(s1)
    with st.container(border=1):
        image_carousel(image_3)
        space(1)
        st.markdown(f"""
        <div style="
            background-color: rgba(0,0,0,.6);padding: 20px;border-radius: 10px;
        "><h3 style="text-align: center">Hotel Class: ⭐2/3</h3><br>
            <p style="margin-left: 5px;"><i>Perfect for Umrah travelers on a 
                    budget, offering comfortable rooms and essential amenities. 
                    Enjoy a restful stay with hotel shuttles to the Haram, 
                    making your pilgrimage convenient without compromising on comfort.</i></p><br>
                    <p style="text-align: center">_______________</p>
                    <p style="text-align: center">↓ Real-Time Avg. Price per Night ↓</p>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a week</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w7d_3.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w7d_3.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a month</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4w_3.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4w_3.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within next 4 months</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4m_3.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4m_3.avg_hotels_per_day.mean())}</p><br>
        </div>""", unsafe_allow_html=True)
        space(1)
    
with c2:
    space(s1)
    with st.container(border=1):
        image_carousel(image_4)
        space(1)
        st.markdown(f"""
        <div style="
            background-color: rgba(0,0,0,.6);padding: 20px;border-radius: 10px;
        "><h3 style="text-align: center">Hotel Class: ⭐4</h3><br>
            <p style="margin-left: 5px;"><i>Experience Umrah with an upgrade: 
                    stay closer to Masjidil Haram, enjoy more spacious rooms, 
                    varied dining options, and improved facilities. 
                    A stay that supports both comfort and devotion, 
                    helping you focus on your spiritual journey.</i></p><br>
                    <p style="text-align: center">_______________</p>
                    <p style="text-align: center">↓ Real-Time Avg. Price per Night ↓</p>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a week</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w7d_4.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w7d_4.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a month</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4w_4.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4w_4.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within next 4 months</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4m_4.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4m_4.avg_hotels_per_day.mean())}</p><br>
        </div>""", unsafe_allow_html=True)
        space(1)
with c3:
    space(s1)
    with st.container(border=1):
        image_carousel(image_5)
        space(1)
        st.markdown(f"""
        <div style="
            background-color: rgba(0,0,0,.6);padding: 20px;border-radius: 10px;
        "><h3 style="text-align: center">Hotel Class: ⭐5</h3><br>
            <p style="margin-left: 5px;"><i>Indulge in the peak Umrah experience. 
                    Luxurious rooms, stunning views, world-class dining, 
                    and premium amenities. 
                    Perfectly located near the Haram, your stay blends devotion, 
                    comfort, and elegance for an unforgettable Umrah.</i></p><br>
                    <p style="text-align: center">_______________</p>
                    <p style="text-align: center">↓ Real-Time Avg. Price per Night ↓</p>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a week</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w7d_5.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w7d_5.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within a month</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4w_5.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4w_5.avg_hotels_per_day.mean())}</p><br>
                    <br><p style="text-align: center;font-size: 14px;margin-bottom: 0">Within next 4 months</p>
                    <p style="text-align: center;font-size: 45px;margin-bottom: 0">{round(w4m_5.avg_price.mean(),2)} €</p>
                    <p style="text-align: center;font-size: 14px;margin-top: 0;color:#81C784">num. of available hotels: {int(w4m_5.avg_hotels_per_day.mean())}</p><br>
        </div>""", unsafe_allow_html=True)
        space(1)

base = run("select * from _gold.base_table;")


w4w = run("select * from _gold.within_4_weeks;")
w4m = run("select * from _gold.within_4_months;")
fy = run("select * from _gold.full_year;")

# st.dataframe(w4m_3.head())
# st.dataframe(run("select * from _gold.base_table where stars <= 3;"))
    



