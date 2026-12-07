# Machine learning con Python

Desafíos del módulo de machine learning: segmentación, clasificación y regresión con scikit-learn, y una serie de tiempo con statsmodels.

## Contenido

| Notebook | Datos | Qué se hace |
|---|---|---|
| desafio2_ML | Facturas de una tienda retail (`Retail_Invoices.xlsx`) | Limpieza de cancelaciones, variables RFM (recencia, frecuencia y monto), transformación logarítmica, K-Means y clustering jerárquico, y descripción de los segmentos de clientes |
| desafio3_ML | Clientes de una empresa de telecomunicaciones (`Telco-Customer-Churn.xlsx`) | Predicción de fuga de clientes con regresión logística, árbol de decisión y random forest, con GridSearchCV y métricas F1, recall y ROC AUC |
| desafio4_ML | Reseñas de ramen (`ramen-ratings.xlsx`) | Clasificación de ramen bueno o malo con regresión logística y SVM, agrupación de categorías poco frecuentes y curva ROC |
| desafio5_ML | Venta de casas (`house_data.xlsx`) | Predicción de precios con Lasso, Ridge, ElasticNet y árbol de decisión, con transformación logarítmica y efecto de la regularización |
| desafio6_ml | Ventas mensuales 2015 a 2018 (`Sales_Data.xlsx`) | Descomposición de la serie, ACF y PACF, test ADF, y comparación de ARIMA y SARIMA |
| **Prueba_ML_precios_vuelos** (proyecto final del módulo) | Precios de pasajes aéreos de clase economy y business (`economy.xlsx` y `business.xlsx`) | Unión de ambas clases, limpieza de precio, escalas y duración, correlaciones por tipo de vuelo, función de preprocesamiento, y predicción del precio con regresión lineal (baseline), Elastic Net, árbol de decisión y random forest con GridSearchCV, evaluados con MAE, RMSE y R² |

La carpeta `utils` tiene las funciones auxiliares que usan los notebooks: informe de calidad de datos, gráficos y matriz de correlación.

La prueba guarda los modelos entrenados en archivos `.pkl`, que no se incluyen en el repositorio.

## Herramientas

Python, pandas, numpy, matplotlib, seaborn, scikit-learn, statsmodels, pmdarima, kneed y plotly.

## Datos

Los archivos de datos fueron provistos en el bootcamp de ciencia de datos de Desafío Latam y se incluyen solo para poder ejecutar los notebooks.
