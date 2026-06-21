# import streamlit as st
# import pickle
# import numpy as np
# import pandas as pd   # ✅ added

# # import the model
# pipe = pickle.load(open('pipe.pkl','rb'))
# df = pickle.load(open('df.pkl','rb'))

# st.title("Laptop Predictor")

# # brand
# company = st.selectbox('Brand',df['Company'].unique())

# # type of laptop
# type = st.selectbox('Type',df['TypeName'].unique())

# # Ram
# ram = st.selectbox('RAM(in GB)',[2,4,6,8,12,16,24,32,64])

# # weight
# weight = st.number_input('Weight of the Laptop')

# # Touchscreen
# touchscreen = st.selectbox('Touchscreen',['No','Yes'])

# # IPS
# ips = st.selectbox('IPS',['No','Yes'])

# # screen size
# screen_size = st.slider('Scrensize in inches', 10.0, 18.0, 13.0)

# # resolution
# resolution = st.selectbox('Screen Resolution',['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

# #cpu
# cpu = st.selectbox('CPU',df['Cpu brand'].unique())

# hdd = st.selectbox('HDD(in GB)',[0,128,256,512,1024,2048])

# ssd = st.selectbox('SSD(in GB)',[0,8,128,256,512,1024])

# gpu = st.selectbox('GPU',df['Gpu brand'].unique())

# os = st.selectbox('OS',df['os'].unique())

# if st.button('Predict Price'):
    
#     ppi = None
#     if touchscreen == 'Yes':
#         touchscreen = 1
#     else:
#         touchscreen = 0

#     if ips == 'Yes':
#         ips = 1
#     else:
#         ips = 0

#     X_res = int(resolution.split('x')[0])
#     Y_res = int(resolution.split('x')[1])
#     ppi = ((X_res**2) + (Y_res**2))**0.5/screen_size

#     # ❌ old (causing error)
#     # query = np.array([company,type,ram,weight,touchscreen,ips,ppi,cpu,hdd,ssd,gpu,os])
#     # query = query.reshape(1,12)

#     # ✅ FIX: use DataFrame instead of numpy array
#     query = pd.DataFrame([[company,type,ram,weight,touchscreen,ips,ppi,cpu,hdd,ssd,gpu,os]],
#                          columns=['Company','TypeName','Ram','Weight','Touchscreen','Ips','ppi','Cpu brand','HDD','SSD','Gpu brand','os'])

#     # ✅ extra safety (remove hidden unicode issues)
#     query = query.applymap(lambda x: str(x).strip() if isinstance(x, str) else x)

#     st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))


import streamlit as st
import pickle
import numpy as np
import pandas as pd

# ---------------- STYLE ---------------- #
st.set_page_config(page_title="Laptop Predictor", page_icon="💻", layout="wide")

st.markdown("""
    <style>
    body {
        background-color: #0e1117;
    }
    .main {
        background: linear-gradient(135deg, #1f1c2c, #928dab);
        padding: 20px;
        border-radius: 15px;
    }
    h1 {
        text-align: center;
        color: #ffffff;
    }
    .stButton>button {
        background-color: #ff4b2b;
        color: white;
        border-radius: 10px;
        height: 50px;
        width: 100%;
        font-size: 18px;
    }
    .stButton>button:hover {
        background-color: #ff416c;
    }
    .result-box {
        background: #1c1f26;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        color: #00ffcc;
        font-size: 24px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- LOAD ---------------- #
pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))

# ---------------- TITLE ---------------- #
st.markdown("<h1>💻 Laptop Price Predictor</h1>", unsafe_allow_html=True)

# ---------------- UI LAYOUT ---------------- #
col1, col2, col3 = st.columns(3)

with col1:
    company = st.selectbox('Brand', df['Company'].unique())
    type = st.selectbox('Type', df['TypeName'].unique())
    ram = st.selectbox('RAM (GB)', [2,4,6,8,12,16,24,32,64])
    weight = st.number_input('Weight (kg)', min_value=0.5, max_value=5.0, step=0.1)

with col2:
    touchscreen = st.selectbox('Touchscreen', ['No','Yes'])
    ips = st.selectbox('IPS Display', ['No','Yes'])
    screen_size = st.slider('Screen Size (inch)', 10.0, 18.0, 13.0)
    resolution = st.selectbox('Resolution',
        ['1920x1080','1366x768','1600x900','3840x2160',
         '3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

with col3:
    cpu = st.selectbox('CPU', df['Cpu brand'].unique())
    hdd = st.selectbox('HDD (GB)', [0,128,256,512,1024,2048])
    ssd = st.selectbox('SSD (GB)', [0,8,128,256,512,1024])
    gpu = st.selectbox('GPU', df['Gpu brand'].unique())
    os = st.selectbox('OS', df['os'].unique())

st.markdown("---")

# ---------------- PREDICTION ---------------- #
if st.button('🚀 Predict Price'):

    if touchscreen == 'Yes':
        touchscreen = 1
    else:
        touchscreen = 0

    if ips == 'Yes':
        ips = 1
    else:
        ips = 0

    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size

    # FIXED QUERY
    query = pd.DataFrame([[company,type,ram,weight,touchscreen,ips,ppi,cpu,hdd,ssd,gpu,os]],
                         columns=['Company','TypeName','Ram','Weight','Touchscreen','Ips','ppi','Cpu brand','HDD','SSD','Gpu brand','os'])

    query = query.applymap(lambda x: str(x).strip() if isinstance(x, str) else x)

    prediction = pipe.predict(query)[0]
    price = int(np.exp(prediction))

    # Styled output
    st.markdown(f'<div class="result-box">💰 Estimated Price: ₹ {price:,}</div>', unsafe_allow_html=True)