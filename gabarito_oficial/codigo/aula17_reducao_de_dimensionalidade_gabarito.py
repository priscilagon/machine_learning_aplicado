# %% [markdown]
# # Gabarito de código — Aula 17
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula17_reducao_de_dimensionalidade.py` (usam variáveis definidas nela).

# %% Referência 17.1
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_esc = StandardScaler().fit_transform(X)

acum = np.cumsum(PCA().fit(X_esc).explained_variance_ratio_)
print('para 90%:', np.argmax(acum >= 0.90) + 1)
print('para 95%:', np.argmax(acum >= 0.95) + 1)
