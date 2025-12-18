import pandas as pd

# Ruta del archivo CSV intermedio
archivo_csv = 'predicciones.csv'

try:
    # Leer el archivo CSV
    data = pd.read_csv(archivo_csv)
    
    # Ordenar los datos por nombre
    data_ordenada = data.sort_values(by='name')
    # Exportar a Excel data ordenada
    archivo_excel = 'predicciones_ordenados.xlsx'
    data_ordenada.to_excel(archivo_excel, index=False)
    print(f"Datos exportados exitosamente a {archivo_excel}")

    # Agrupar los maximos goleadores durante 90 min  
    max_goleadores = data.groupby(['league', 'position', 'name'], as_index=False).agg({'goals_score': 'max'})
    # Exportar a Excel 
    archivo_excel = 'maximos_goleadores.xlsx'
    max_goleadores.to_excel(archivo_excel, index=False)
    print(f"Datos exportados exitosamente a {archivo_excel}")
 
    # Agregado : Agrupar los maximos de la eficiencia del jugador durante 90 min  
    max_goleadores_efic = data.groupby(['league', 'position', 'name'], as_index=False).agg({'offensive_efficiency_per90': 'max'})
    # Exportar a Excel 
    archivo_excel = 'maximos_goleadores_efic.xlsx'
    max_goleadores_efic.to_excel(archivo_excel, index=False)
    print(f"Datos exportados exitosamente a {archivo_excel}")
 
 
 except Exception as e:
    print(f"Error al transformar los datos: {e}")