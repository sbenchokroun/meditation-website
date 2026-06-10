import streamlit as st
import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt

from meditation import params
from pathlib import Path

# from meditation.api.fast import model_pred_task1
# from meditation.interface.main import pred_task1


## select box from dataframe
## plot eeg

API_URL = st.secrets["API_URL"]
ROOT = os.getcwd()
API_URL

@st.cache_data
def load_participants(file) -> pd.DataFrame:
    return pd.read_csv(file, sep='\t')

@st.cache_data
def load_eeg(file) -> np.array:
    return np.load(file)

@st.cache_data
def get_api_hello():
    #res = f"{API_URL}/"
    return root()

@st.cache_data
def api_predict_task1():
    # return pred_task1(sujets=1,labels=restCE01,sessions=premedita,window_size=1000,step=1000,start=0)
    return 1 #pred_task1()




st.markdown("""# Projet Medidation""")
# st.markdown("""## This is a sub header""")
# st.markdown("""This is text""")

# df = pd.DataFrame({
# 'first column': list(range(1, 11)),
# 'second column': np.arange(10, 101, 10)
# })

message = get_api_hello()
message


# choose participant
df = load_participants(f"{ROOT}/data/participants_modif.tsv")
# subjects = st.dataframe(df.head())

values = df['firstname'].tolist()
options = df['participant_id'].tolist()
dic = dict(zip(options, values))

a = st.sidebar.selectbox('Choose a participant', options, format_func=lambda x: dic[x])
st.write(a)


# choose eeg file
level_two_options = {
    "Phases" : ['premedita','postmedita'],
    "Meditation" : ['Breath','Mantra','Long mantra']
}
first_choice = "Phases"
first_choice = st.sidebar.selectbox("First level options", ['Phases','Meditation'])
second_choice = st.sidebar.selectbox("Second level options", level_two_options[first_choice])
st.write("You chose: ", second_choice)


# query = '/predict/task1?sujets=1&labels=Medita&labels=slMedita&labels=restCE01&sessions=premedita&window_size=1000&step=1000&start=0'
# predictions,test,accuracy_score,classification_report,Confusion_matrix = api_predict(query)
# predictions
dict = api_predict_task1()
dict


## Fichier à afficher :
fic="/Users/nlegeai/code/sbenchokroun/meditation/raw_data/derivatives/ml_preproc_data/sub-001/sub-001_ses-premedita_task-slMedita_eeg_preproc.npy"
# fic="/Users/nlegeai/code/sbenchokroun/meditation/raw_data/derivatives/ml_preproc_data/sub-074/sub-074_ses-premedita_task-restOE_eeg_preproc.npy"

arr = load_eeg(fic)
# disp = st.dataframe(pd.DataFrame(arr).head())

# -------------------------------------------------- #
# Visualiser les 5 premières secondes (250Hz x 5s)
# -------------------------------------------------- #
sampling_rate = 250
secondes = 5
n_samples = sampling_rate * secondes
time = np.linspace(0, secondes, n_samples)

fig, axes = plt.subplots(10, 1, figsize=(15, 10), sharex=True)

for i, ax in enumerate(axes):
    ax.plot(time, arr[i, :n_samples], linewidth=0.8)
    ax.set_ylabel(f"Canal {i+1} (µV)")
    ax.set_ylim(-100, 100)

axes[-1].set_xlabel("Temps (secondes)")
fig.suptitle("Signal EEG — Méditation (5 premières secondes)", fontsize=14)
plt.tight_layout()
plt.show()
# st.pyplot(plt.gcf())
st.pyplot(fig)
plt.close(fig)


# # -------------------------------------------------- #
# # Paramètres interactifs dans la sidebar
# # -------------------------------------------------- #
# # st.sidebar.header("Paramètres")

# sampling_rate = 250 #st.sidebar.number_input("Fréquence d'échantillonnage (Hz)", value=250, step=1)
# secondes = 5 #st.sidebar.slider("Durée à afficher (s)", min_value=1, max_value=30, value=5)
# # n_canaux = min(arr.shape[0], 10)
# canaux_affiches = 10 #st.sidebar.slider("Nombre de canaux", min_value=1, max_value=n_canaux, value=n_canaux)
# ylim = 100 #st.sidebar.slider("Amplitude µV (±)", min_value=10, max_value=500, value=100)

# # -------------------------------------------------- #
# # Calcul
# # -------------------------------------------------- #
# n_samples = min(sampling_rate * secondes, arr.shape[1])
# time = np.linspace(0, secondes, n_samples)

# # -------------------------------------------------- #
# # Affichage Matplotlib → st.pyplot
# # -------------------------------------------------- #
# fig, axes = plt.subplots(canaux_affiches, 1, figsize=(15, canaux_affiches * 1.2), sharex=True)

# if canaux_affiches == 1:
#     axes = [axes]  # uniformiser pour la boucle

# for i, ax in enumerate(axes):
#     ax.plot(time, arr[i, :n_samples], linewidth=0.8)
#     ax.set_ylabel(f"Canal {i+1} (µV)", fontsize=8)
#     ax.set_ylim(-ylim, ylim)

# axes[-1].set_xlabel("Temps (secondes)")
# fig.suptitle(f"Signal EEG — {secondes} premières secondes", fontsize=14)
# plt.tight_layout()

# st.pyplot(fig)
# plt.close(fig)  # libère la mémoire

# # -------------------------------------------------- #
# # Infos sur le fichier
# # -------------------------------------------------- #
# st.sidebar.markdown("---")
# st.sidebar.write(f"**Forme du tableau :** {arr.shape}")
# st.sidebar.write(f"**Durée totale :** {arr.shape[1] / sampling_rate:.1f} s")
# st.sidebar.write(f"**Canaux disponibles :** {arr.shape[0]}")
