from eda import cargar_limpio, separar_por_fecha, imputar_mediana, preparar_xy
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, confusion_matrix
import pandas as pd


def preparar_datos(ruta, fecha_corte):
    df = cargar_limpio(ruta)
    df_entrenamiento, df_prueba = separar_por_fecha(df, fecha_corte)
    df_entrenamiento_imp, df_prueba_imp = imputar_mediana(df_entrenamiento, df_prueba)
    X_entrenamiento, y_entrenamiento = preparar_xy(df_entrenamiento_imp)
    X_prueba, y_prueba = preparar_xy(df_prueba_imp)

    return X_entrenamiento, y_entrenamiento, X_prueba, y_prueba

def entrenar_rf(X, y, max_depth=None, min_samples_leaf=1):
    rf = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42, n_jobs=1, max_depth=max_depth, min_samples_leaf=min_samples_leaf)
    return rf.fit(X, y)

def evaluar(modelo, X, y, umbral=0.5):
    y_proba = modelo.predict_proba(X)[:, 1]
    y_pred = (y_proba >= umbral).astype(int)

    precision = precision_score(y, y_pred, zero_division=0)
    recall = recall_score(y, y_pred)
    average_precision = average_precision_score(y, y_proba)
    matriz_confusion = confusion_matrix(y, y_pred)

    return {
        "precision": precision,
        "recall": recall,
        "average_precision": average_precision,
        "confusion_matrix": matriz_confusion
    }

def seleccionar_variables(modelo, X, n):
    importances = modelo.feature_importances_
    indices = importances.argsort()[::-1]
    selected_indices = indices[:n]
    selected_features = X.columns[selected_indices]
    return selected_features


if __name__ == "__main__":
    ruta = "data/secom_limpio.csv"
    fecha_corte = "2008-10-01"
    X_entrenamiento, y_entrenamiento, X_prueba, y_prueba = preparar_datos(ruta, fecha_corte)

    rf = entrenar_rf(X_entrenamiento, y_entrenamiento)
    variables = seleccionar_variables(rf, X_entrenamiento, 30)

    X_entrenamiento_sel = X_entrenamiento[variables]
    X_prueba_sel = X_prueba[variables]

    rf2 = entrenar_rf(X_entrenamiento_sel, y_entrenamiento, max_depth=5, min_samples_leaf=10)

    print("Entrenamiento:", evaluar(rf2, X_entrenamiento_sel, y_entrenamiento))
    print("Prueba:", evaluar(rf2, X_prueba_sel, y_prueba))
    print("Azar:", y_prueba.mean())