import streamlit as st
import pandas as pd

import folium
from streamlit_folium import st_folium

import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point
import pandas as pd
import io
from matplotlib.patches import Patch


# def run_map_point():
#     st.subheader("🗺️ Карта СНТ")
#
#     # Данные участков (в реальном проекте загружайте из CSV)
#     plots_data = pd.read_excel('Координаты.xlsx')
#
#     # Фильтр
#     status_filter = st.multiselect(
#         "Фильтр по статусу",
#         ["активен", "должник", "новый"],
#         default=["активен", "должник", "новый"]
#     )
#     filtered = plots_data[plots_data['status'].isin(status_filter)]
#
#     # Создание карты
#     if not filtered.empty:
#         geometry = [Point(xy) for xy in zip(filtered['lon'], filtered['lat'])]
#         gdf = gpd.GeoDataFrame(filtered, geometry=geometry, crs={'init': 'epsg:4326'})
#         fig, ax = plt.subplots(figsize=(12, 8))
#
#         color_map = {'активен': 'green', 'должник': 'red', 'новый': 'orange'}
#         gdf['color'] = gdf['status'].map(color_map)
#
#         scatter = ax.scatter(
#             gdf.geometry.x, gdf.geometry.y,
#             c=gdf['color'],
#             alpha=0.7,
#             edgecolors='black',
#             linewidths=1,
#         )
#
#         for idx, row in gdf.iterrows():
#             ax.annotate(
#                 f"{row['id']}\n{row['owner']}",
#                 (row.geometry.x, row.geometry.y),
#                 xytext=(5, 5),
#                 textcoords='offset points',
#                 fontsize=8,
#                 bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8)
#             )
#
#         ax.set_title('Карта участников СНТ "Ясень-2"', fontsize=16, pad=20)
#         ax.set_xlabel('Долгота', fontsize=12)
#         ax.set_ylabel('Широта', fontsize=12)
#         ax.grid(True, alpha=0.3, linestyle='--')
#
#         legend_elements = [
#             Patch(facecolor='green', alpha=0.7, label='Активен'),
#             Patch(facecolor='red', alpha=0.7, label='Должник'),
#             Patch(facecolor='orange', alpha=0.7, label='Новый'),
#         ]
#
#         ax.legend(handles=legend_elements, loc='upper right')
#
#         st.pyplot(fig)
#
#     else:
#         st.warning("Нет участков с выбранными статусами")
#
#     # Таблица участков
#     st.write(f"Показано участков: {len(filtered)}")
#     st.dataframe(filtered[['owner', 'address', 'status']], use_container_width=True)

def run_map_point():
    st.subheader("🗺️ Карта СНТ")
    
    # Данные участков (в реальном проекте загружайте из CSV)
    plots_data = pd.read_excel('Координаты.xlsx')
    # plots_data = pd.DataFrame({
    #     "id": [1, 2, 3, 4],
    #     "owner": ["Иванов И.И.", "Петров П.П.", "Сидоров С.С.", "Козлов В.В."],
    #     "address": ["ул.Центральная 5", "ул.Садовая 12", "ул.Лесная 8", "ул.Полевая 3"],
    #     "lat": [55.751, 55.752, 55.753, 55.750],
    #     "lon": [37.617, 37.618, 37.619, 37.616],
    #     "status": ["активен", "должник", "активен", "новый"]
    # })
    
    # Фильтр
    status_filter = st.multiselect(
        "Фильтр по статусу",
        ["активен", "должник", "новый"],
        default=["активен", "должник", "новый"]
    )
    filtered = plots_data[plots_data['status'].isin(status_filter)]
    
    # Создание карты
    if not filtered.empty:
        center = [filtered['lat'].mean(), filtered['lon'].mean()]
        m = folium.Map(location=center, zoom_start=15)
        
        for _, row in filtered.iterrows():
            color = "green" if row['status'] == "активен" else "red" if row['status'] == "должник" else "orange"
            popup = f"""
            <b>{row['owner']}</b><br>
            {row['address']}<br>
            Статус: {row['status']}
            """
            folium.Marker(
                [row['lat'], row['lon']],
                popup=popup,
                icon=folium.Icon(color=color, icon="home", prefix='fa')
            ).add_to(m)
        
        st_folium(m, width=900, height=700)
    else:
        st.warning("Нет участков с выбранными статусами")
    
    # Таблица участков
    st.write(f"Показано участков: {len(filtered)}")
    st.dataframe(filtered[['owner', 'address', 'status']], use_container_width=True)

