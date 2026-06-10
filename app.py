import streamlit as st
import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt
import requests
import pathlib

from meditation import params
from pathlib import Path
# from meditation.api.fast import hello

# from meditation.api.fast import model_pred_task1
# from meditation.interface.main import pred_task1


API_URL = st.secrets["API_URL"]
DATAFILE_PATH= st.secrets["DATAFILE_PATH"]
ROOT = os.getcwd()
API_URL
ROOT
DATAFILE_PATH
# ROOT2 = st.secrets["ROOT"]
# os.system(ROOT2)


# @st.cache_data
def load_participants(file) -> pd.DataFrame:
    return pd.read_csv(file, sep='\t')

@st.cache_data
def load_eeg(file) -> np.array:
    return np.load(file)

@st.cache_data
def get_api_hello():
    return requests.get(f"{API_URL}/").json()

@st.cache_data
def api_predict_task1_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")

@st.cache_data
def api_predict_task2_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")

@st.cache_data
def api_predict_task1_intra():
    return requests.get(f"{API_URL}/predict/task1_intra")


st.markdown("""# Projet Meditation""")
# st.markdown("""## This is a sub header""")
# st.markdown("""This is text""")

# df = pd.DataFrame({
# 'first column': list(range(1, 11)),
# 'second column': np.arange(10, 101, 10)
# })

message = get_api_hello()
message


# choose participant
df = load_participants("data/participants_modif.tsv")
# subjects = st.dataframe(df.head())

values = df['firstname'].tolist()
options = df['participant_id'].tolist()
dic = dict(zip(options, values))

sujet = st.sidebar.selectbox('Choose a participant', options, format_func=lambda x: dic[x])
st.write(sujet)
st.write(df[df['participant_id']==sujet]['firstname'])


f"""
  ## Prediction task1 intra for subject {sujet}
"""
st.markdown("""## Prediction task1 intra""")
# query = '/predict/task1?sujets=1&labels=Medita&labels=slMedita&labels=restCE01&sessions=premedita&window_size=1000&step=1000&start=0'
# predictions,test,accuracy_score,classification_report,Confusion_matrix = api_predict(query)
# predictions
# res = api_predict_task1_intra()
# res




# choose eeg file
level_two_options = {
    "Phases" : ['Pre-train','Post-train'],
    "Meditation type" : ['Breath','Mantra','Long mantra']
}
first_choice = "Phases"
first_choice = st.sidebar.selectbox("Que souhaitez-vous prédire ?", ['Suis-je en méditation','Quel type de méditation'])
# second_choice = st.sidebar.selectbox("Quel type de méditation souhaitez-vous ?", level_two_options[first_choice])
# st.write("You chose: ", second_choice)


eeg_file = st.file_uploader('Déposez ici votre enregistrement EEG')
arr = load_eeg(eeg_file)


f"""
  ## Display EEG file {sujet}
"""

# fic=f"{DATAFILE_PATH}/{sujet}/{sujet}_ses-premedita_task-restOE_eeg_preproc.npy"
# meditation_bucket_2271/raw_data/derivatives/ml_preproc_data/{sujet}/{sujet}_ses-premedita_task-slMedita_eeg_preproc.npy
# fic="/Users/nlegeai/code/sbenchokroun/meditation/raw_data/derivatives/ml_preproc_data/sub-074/sub-074_ses-premedita_task-restOE_eeg_preproc.npy"

# st.write(arr[0,:,:])

_arr = arr[:,:,0]

# -------------------------------------------------- #
# Visualiser les 5 premières secondes (250Hz x 5s)
# -------------------------------------------------- #
sampling_rate = 250
secondes = 5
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


files = {"file":(eeg_file.name, eeg_file.getvalue())}

st.write(eeg_file.name)
response = requests.post("https://meditation-523364270055.europe-west1.run.app/predict/task1_intra", files=files)

st.write(response.status_code)

prediction = response.json()

st.write(prediction)
# pred = prediction['fare']

# st.header(f'Fare amount: ${round(pred, 2)}')
