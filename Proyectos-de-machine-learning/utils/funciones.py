import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score, precision_score, recall_score,f1_score, roc_auc_score

def calidad_datos(datos):
    tamaño_datos = datos.shape[0] # total de datos
    tipos = pd.DataFrame(datos.dtypes, columns=['Tipo']) 
    proporcion_nulos = pd.DataFrame(datos.isnull().sum() / tamaño_datos * 100, columns=['%_Nulos']) # proporcion de valores nulos
    proporcion_0 = pd.DataFrame([round(datos.loc[datos[col] == 0].shape[0] / tamaño_datos * 100, 2) for col in datos.columns], \
                             columns=['%_0'], index=datos.columns) # proporcion de valores 0
    resumen = datos.describe(include='all').T # resumen estadistico de los datos con Transpose para que las columnas sean los indices
    resumen['IQR'] = resumen['75%'] - resumen['25%']
    resumen['lim_superior'] = resumen['75%'] + 1.5 * resumen['IQR']
    resumen['lim_inferior'] = resumen['25%'] - 1.5 * resumen['IQR']
    resumen['%_atipicos'] = [round(datos[(datos[col] < resumen.loc[col, 'lim_inferior']) | (datos[col] > resumen.loc[col, 'lim_superior'])].shape[0] \
                                / tamaño_datos * 100, 2) for col in datos.columns]
    # proporcion de valores atipicos, considerando que un valor es atipico si esta fuera del rango intercuartilico (IQR)
    return pd.concat([tipos, proporcion_nulos, proporcion_0, resumen], axis=1).sort_values(by='Tipo')
    # axis 1 para concatenar horizontalmente. Sort values para ordenar por tipo de dato (int, float, object).


def matriz_correlacion(datos):
    plt.figure(figsize = (14,14))
    correlaciones = datos.select_dtypes(include=[np.number]).corr()
    mask = np.triu(np.ones_like(correlaciones, dtype=bool))
    sns.heatmap(correlaciones, mask = mask, annot = True, cmap = 'coolwarm', vmin = -1, vmax = 1)
    plt.title('Matriz de Correlación')
    plt.show()

def graficos(datos, cols):
    num_filas = (len(cols) + 2) // 3
    plt.figure(figsize=(15, 3.5 * num_filas))

    for n, col in enumerate(cols):
        plt.subplot(num_filas, 3, n + 1)
        if datos[col].dtype == 'object' or datos[col].nunique() <= 10:
            sns.countplot(y=datos[col], order=datos[col].value_counts().index)
            plt.title(f'Frecuencias de {col}')
        else:
            sns.histplot(datos[col], kde=True, color='salmon')
            plt.title(f'Distribución de {col}')

    plt.tight_layout()
    plt.show()

def graficos_boxplot(datos, cols):
    num_filas = (len(cols) + 2) // 3
    plt.figure(figsize=(15, 3.5 * num_filas))

    for n, col in enumerate(cols):
        plt.subplot(num_filas, 3, n + 1)
        sns.boxplot(x=datos[col], color='salmon')
        plt.title(f'Boxplot de {col}')

    plt.tight_layout()
    plt.show()


def evaluar_modelo(modelo, X_test, y_test):
    y_pred = modelo.predict(X_test)
    y_prob = modelo.predict_proba(X_test)[:, 1]

    return {
        'Accuracy': accuracy_score(y_test, y_pred),
        'Precision': precision_score(y_test, y_pred),
        'Recall': recall_score(y_test, y_pred),
        'F1': f1_score(y_test, y_pred),
        'ROC AUC': roc_auc_score(y_test, y_prob)
    }

def eliminar_atipicos(df, col, metodo='iqr', k=1.5, percentil=0.99):
    """
    Elimina filas con valores atípicos en una columna.
    metodo='iqr'       -> fuera de [Q1 - k*IQR, Q3 + k*IQR]
    metodo='percentil' -> sobre el percentil indicado (por defecto 0.99)
    """
    if metodo == 'iqr':
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        inferior, superior = q1 - k * iqr, q3 + k * iqr
    elif metodo == 'percentil':
        inferior, superior = df[col].min(), df[col].quantile(percentil)
    else:
        raise ValueError("metodo debe ser 'iqr' o 'percentil'")

    mask = (df[col] >= inferior) & (df[col] <= superior)
    print(f'{col}: se eliminan {(~mask).sum()} filas ({(~mask).mean():.1%}). '
          f'Límites: [{inferior:,.0f}, {superior:,.0f}]')
    return df[mask].reset_index(drop=True)