import cartopy.crs as ccrs
import matplotlib.pyplot as plt

# Создаем новый график с указанной проекцией PlateCarree
ax = plt.axes(projection=ccrs.PlateCarree())

# Добавляем стандартное изображение карты мира на график
ax.stock_img()

# Устанавливаем координаты для городов New York и Delhi
ny_lon, ny_lat = -75, 43
delhi_lon, delhi_lat = 77.23, 28.61

# Рисуем линию, представляющую маршрут между городами New York и Delhi
plt.plot([ny_lon, delhi_lon], [ny_lat, delhi_lat],
         color='blue', linewidth=2, marker='o',
         transform=ccrs.Geodetic(),  # Используем геодезическую проекцию для преобразования координат
         )

# Рисуем пунктирную линию между городами New York и Delhi
plt.plot([ny_lon, delhi_lon], [ny_lat, delhi_lat],
         color='gray', linestyle='--',
         transform=ccrs.PlateCarree(),  # Используем проекцию PlateCarree для преобразования координат
         )

# Добавляем подпись "New York" к точке с координатами города New York
plt.text(ny_lon - 3, ny_lat - 12, 'New York',
         horizontalalignment='right',  # Горизонтальное выравнивание текста
         transform=ccrs.Geodetic()  # Используем геодезическую проекцию для преобразования координат
         )

# Добавляем подпись "Delhi" к точке с координатами города Delhi
plt.text(delhi_lon + 3, delhi_lat - 12, 'Delhi',
         horizontalalignment='left',  # Горизонтальное выравнивание текста
         transform=ccrs.Geodetic()  # Используем геодезическую проекцию для преобразования координат
         )

# Отображаем график
plt.show()