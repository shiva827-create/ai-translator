import streamlit as st
from deep_translator import GoogleTranslator

# వెబ్‌సైట్ సెట్టింగ్స్
st.set_page_config(page_title="AI Translator", page_icon="🌍", layout="centered")

st.title("🌍 నా సొంత AI ట్రాన్స్‌లేటర్")
st.write("---")
st.markdown("### **మీకు కావాల్సిన టెక్స్ట్‌ని టైప్ చేసి, నచ్చిన భాషలోకి మార్చుకోండి!**")

# మన వెబ్‌సైట్‌లో ఉండే భాషలు
languages = {
    'తెలుగు (Telugu)': 'te', 
    'హిందీ (Hindi)': 'hi', 
    'తమిళ్ (Tamil)': 'ta', 
    'మలయాళం (Malayalam)': 'ml',
    'స్పానిష్ (Spanish)': 'es',
    'ఫ్రెంచ్ (French)': 'fr',
    'ఇంగ్లీష్ (English)': 'en'
}

# ఏ భాషలోకి మార్చాలో సెలెక్ట్ చేసుకోవడానికి ఆప్షన్
target_lang = st.selectbox("ఈ కింద ఉన్న ఏ భాషలోకి అనువదించాలి?", list(languages.keys()))

# యూజర్ టైప్ చేయడానికి ఒక పెద్ద బాక్స్
text_to_translate = st.text_area("📝 మీ టెక్స్ట్ ఇక్కడ టైప్ చేయండి (ఉదాహరణకు ఇంగ్లీష్ లో):", height=150)

st.write("---")

# బటన్ అండ్ ట్రాన్స్‌లేషన్ లాజిక్
if st.button("🚀 అనువదించు (Translate)", use_container_width=True):
    if text_to_translate:
        try:
            # యూజర్ సెలెక్ట్ చేసుకున్న భాష కోడ్ తీసుకుంటున్నాం
            target_code = languages[target_lang]
            
            # AI ట్రాన్స్‌లేటర్ కి పని అప్పగిస్తున్నాం
            translated_text = GoogleTranslator(source='auto', target=target_code).translate(text_to_translate)
            
            st.success("### ✅ మీ అనువాదం:")
            st.info(translated_text)
            
        except Exception as e:
            st.error("ఓప్స్! ఏదో ఎర్రర్ వచ్చింది బ్రో. మళ్ళీ ట్రై చెయ్.")
    else:
        st.warning("ముందు ఏదైనా టెక్స్ట్ టైప్ చెయ్ తమ్ముడూ!")