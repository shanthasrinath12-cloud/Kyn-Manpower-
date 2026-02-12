# Kyn-Manpower-
import streamlit as st
import pandas as pd
from datetime import datetime
import os

# දත්ත සේව් කරන තැන
DATA_FILE = "attendance.csv"

# 1. සේවක ලැයිස්තුව (ඔබේ සේවකයන්ගේ නම් මෙතනට දාන්න)
EMPLOYEES = ["අමල් පෙරේරා", "සුනිල් ශාන්ත", "නිමල් සිරි", "කමල් ගුණරත්න"]
SECTIONS = ["Construction", "Cleaning", "Loading", "Office"]

# ෆයිල් එකක් නැත්නම් අලුතින් හදාගැනීම
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Name", "Section", "Status"])
    df.to_csv(DATA_FILE, index=False)

st.title("👷 Manpower Daily App")

# 2. සේවකයාට පෙනෙන කොටස
st.subheader("පැමිණීම සටහන් කරන්න")
name = st.selectbox("ඔබේ නම තෝරන්න:", EMPLOYEES)
section = st.selectbox("අංශය තෝරන්න:", SECTIONS)

if st.button("✅ Mark Attendance"):
    # දැනට තියෙන දත්ත බලනවා
    df = pd.read_csv(DATA_FILE)
    
    # අද දිනය සහ වෙලාව
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # අලුත් පේළියක් එකතු කිරීම
    new_data = pd.DataFrame([[now, name, section, "Present"]], 
                            columns=["Date", "Name", "Section", "Status"])
    
    df = pd.concat([df, new_data], ignore_index=False)
    df.to_csv(DATA_FILE, index=False) # සේව් කිරීම
    
    st.success(f"{name} - ඔබේ පැමිණීම සටහන් වුණා!")
    st.balloons()

st.divider()

# 3. Admin ට පමණක් පෙනෙන කොටස
if st.checkbox("📊 වාර්තා බලන්න"):
    df_view = pd.read_csv(DATA_FILE)
    st.write(df_view)
    
    # CSV එක බාගත කරගැනීමට (Download)
    csv = df_view.to_csv(index=False).encode('utf-8')
    st.download_button("Download Report", csv, "report.csv", "text/csv")
