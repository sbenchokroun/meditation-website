import streamlit as st
import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt
import requests
# import pathlib

# from meditation import params
from pathlib import Path


API_URL = st.secrets["API_URL"]
DATAFILE_PATH= st.secrets["DATAFILE_PATH"]
ROOT = os.getcwd()
API_URL
ROOT
DATAFILE_PATH


# @st.cache_data
def load_participants(file) -> pd.DataFrame:
    return pd.read_csv(file, sep='\t')

@st.cache_data
def load_eeg(file) -> np.array:
    return np.load(file)

# @st.cache_data
# def get_api_hello():
#     return requests.get(f"{API_URL}/").json()

@st.cache_data
def api_predict_task1_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")

@st.cache_data
def api_predict_task2_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")

@st.cache_data
def api_predict_task1_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")


# st.markdown("""# Projet Meditation""")
titre_1 = '<b><center><p style="font-family:sans-serif; color:Green; font-size: 42px;">Méditez-vous ?</p></center></b>'
st.markdown(titre_1, unsafe_allow_html=True)

# choose participant
df = load_participants("data/participants_modif.tsv")
# subjects = st.dataframe(df.head())

values = df['firstname'].tolist()
options = df['participant_id'].tolist()
dic = dict(zip(options, values))

sujet = st.sidebar.selectbox('Choose a participant', options, format_func=lambda x: dic[x])
firstname = df.loc[df['participant_id'] == sujet, 'firstname'].values[0]



# choose eeg file
level_two_options = {
    "Phases" : ['Pre-train','Post-train'],
    "Meditation type" : ['Breath','Mantra','Long mantra']
}
first_choice = "Phases"
first_choice = st.sidebar.selectbox("Que souhaitez-vous prédire ?", ['Suis-je en méditation','Quel type de méditation'])
# second_choice = st.sidebar.selectbox("Quel type de méditation souhaitez-vous ?", level_two_options[first_choice])
# st.write("You chose: ", second_choice)

try:
    eeg_file = st.file_uploader('Déposez ici votre enregistrement EEG')
    arr = load_eeg(eeg_file)
except (TypeError, NameError, AttributeError):
    pass  #st.markdown("""Veuillez choisir un fichier d'ondes cérébrales""")




f"""
  ## Display EEG file subject {sujet}
"""
# fic=f"{DATAFILE_PATH}/{sujet}/{sujet}_ses-premedita_task-restOE_eeg_preproc.npy"
# meditation_bucket_2271/raw_data/derivatives/ml_preproc_data/{sujet}/{sujet}_ses-premedita_task-slMedita_eeg_preproc.npy
# fic="/Users/nlegeai/code/sbenchokroun/meditation/raw_data/derivatives/ml_preproc_data/sub-074/sub-074_ses-premedita_task-restOE_eeg_preproc.npy"

# st.write(arr[0,:,:])


# -------------------------------------------------- #
# Visualiser les 5 premières secondes (250Hz x 5s)
# -------------------------------------------------- #
try:
    _arr = arr[:,:,0]
    # sampling_rate = 250
    # secondes = 5
    # n_samples = sampling_rate * secondes
    # time = np.linspace(0, secondes, n_samples)

    fig, axes = plt.subplots(10, 1, figsize=(15, 10), sharex=True)

    # for i, ax in enumerate(axes):
    #     ax.plot(time, _arr[i, :n_samples], linewidth=0.8)
    #     # ax.plot(time, arr[i,:,:n_samples], linewidth=0.8)
    #     ax.set_ylabel(f"Canal {i+1} (µV)")
    #     ax.set_ylim(-100, 100)

    for i, ax in enumerate(axes):
        ax.plot(_arr[i,:], linewidth=0.8)
        ax.set_ylabel(f"Sample {i+1} (µV)")
        ax.set_ylim(-100, 100)

    axes[-1].set_xlabel("Temps (secondes)")
    fig.suptitle("Signal EEG — Méditation (5 premières secondes)", fontsize=14)
    plt.tight_layout()
    plt.show()
    # st.pyplot(plt.gcf())
    st.pyplot(fig)
    plt.close(fig)
except (TypeError, NameError, AttributeError):
    pass  #st.markdown("""Veuillez choisir un fichier d'ondes cérébrales""")



f"""
  ## Prediction task1 intra for subject {sujet} {firstname}
"""
try:
    files = {"file":(eeg_file.name, eeg_file.getvalue())}
    # st.write(eeg_file.name)
    with st.spinner('Veuillez patienter ...'):
        response = requests.post("https://meditation-523364270055.europe-west1.run.app/predict/task1_intra", files=files)

        # st.write(response.status_code)

        if response.json()['prediction']==0:
            st.markdown("""## Repos """)
        else:
            st.markdown("""## Meditation """)

except (TypeError, NameError, AttributeError):
    pass  #st.markdown("""Veuillez choisir un fichier d'ondes cérébrales""")


f"""
  ## Prediction task1 intra for subject {sujet} {firstname}
"""
try:
    files = {"file":(eeg_file.name, eeg_file.getvalue())}
    # st.write(eeg_file.name)
    with st.spinner('Veuillez patienter ...'):
        response = requests.post("https://meditation-523364270055.europe-west1.run.app/predict/task1_intra", files=files)

        # st.write(response.status_code)

        if response.json()['prediction']==0:
            st.markdown("""## Repos """)
        else:
            st.markdown("""## Meditation """)

except (TypeError, NameError, AttributeError):
    pass  #st.markdown("""Veuillez choisir un fichier d'ondes cérébrales""")
