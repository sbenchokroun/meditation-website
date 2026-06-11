import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests

API_URL = st.secrets["API_URL"]

st.set_page_config(layout="centered")

# @st.cache_data
def load_participants(file) -> pd.DataFrame:
    return pd.read_csv(file, sep='\t')

@st.cache_data
def load_eeg(file) -> np.array:
    return np.load(file)

titre_1 = '<b><center><p style="font-family:sans-serif; color:Green; font-size: 42px;">Méditez-vous ?</p></center></b>'
st.markdown(titre_1, unsafe_allow_html=True)

subject_type = st.radio(
    "S'agit-il d'un sujet déjà connu ou non ?",
    ["Oui, il s'agit d'un sujet déjà connu", "Non, il s'agit d'un sujet inconnu"]
)

try:
    eeg_file = st.file_uploader('Déposez ici votre enregistrement EEG')
    arr = load_eeg(eeg_file)
except (TypeError, NameError, AttributeError):
    pass  #st.markdown("""Veuillez choisir un fichier d'ondes cérébrales""")




if subject_type == "Oui, il s'agit d'un sujet déjà connu":
    url = f"{API_URL}/predict/task1_intra"
    title = "Notre prédiction pour un sujet déjà connu"
elif subject_type == "Non, il s'agit d'un sujet inconnu":
    url = f"{API_URL}/predict/task_inter"
    title = "Notre prédiction pour un sujet inconnu"

# f"""
#   ##  '<b><p style="font-family:sans-serif; color:Green; font-size: 42px;">{title}</p></b>'
# """
titre_2 = '<b><p style="font-family:sans-serif; color:Green; font-size: 30px;">'+title+'</p></b>'
st.markdown(titre_2, unsafe_allow_html=True)

try:
    files = {"file":(eeg_file.name, eeg_file.getvalue())}

    with st.spinner('La prédiction est imminente ...'):
        response = requests.post(url, files=files).json()

        if response['prediction']==0:
            state = "Repos"
        elif response['prediction'] == 1 :
            state = "Méditation"
        else:
            state = None

        if "type de meditation" in response:
            if response["type de meditation"] == 0:
                meditation_type = "HK (Mantra Hare Krishna)"
            elif response["type de meditation"] == 1:
                meditation_type = "BF (Breath Focus, méditation pleine conscience)"
            elif response["type de meditation"] == 2:
                meditation_type = "SA (Mantra SA-TA-NA-MA)"
            else:
                meditation_type = None
        else:
            meditation_type = None

        if state and meditation_type:
            col1, col2 = st.columns([1,2])
            col1.metric("État", state, border=True)
            col2.metric("Type de méditation", meditation_type, border=True)
        elif state:
            st.metric("État", state)

except (TypeError, NameError, AttributeError):
    pass



# f"""
#   ## Signal EEG du sujet
# """
titre_3 = '<b><p style="font-family:sans-serif; color:Green; font-size: 30px;">Signal EEG du sujet</p></b>'
st.markdown(titre_3, unsafe_allow_html=True)

# -------------------------------------------------- #
# Visualiser les 4 premières secondes (250Hz x 4s)
# -------------------------------------------------- #
try:
    _arr = arr[:,:,0]

    fig, axes = plt.subplots(3, 1, figsize=(10, 10), sharex=True)

    for i, ax in enumerate(axes):
        ax.plot(_arr[i,:(4 * 250)], linewidth=0.8)
        ax.set_ylabel(f"Sample {i+1}")
        ax.set_ylim(-100, 100)

    axes[-1].set_xlabel("Temps (secondes)")
    fig.suptitle("Signal EEG — Méditation (4 premières secondes)", fontsize=14)
    plt.tight_layout()
    plt.show()
    # st.pyplot(plt.gcf())
    st.pyplot(fig)
    plt.close(fig)
except (TypeError, NameError, AttributeError):
    pass
