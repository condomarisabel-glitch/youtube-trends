import csv
import matplotlib.pyplot as plt
import numpy as np

# Leemos el archivo CSV
videos = []
with open("youtube_top5000_metrics.csv", "r", encoding="utf-8") as archivo:
    datos = csv.DictReader(archivo)
    for fila in datos:
        videos.append(fila)
# Funcion para convertir valores a numeros
def numero(valor):
    if valor == "":
        return 0
    return int(float(valor))
# 1. Informacion general
def informacion():
    print("\nINFORMACION GENERAL")
    print("Total de videos:", len(videos))

    canales = []
    categorias = []
    for video in videos:
        if video["channel_name"] not in canales:
            canales.append(video["channel_name"])
        if video["category_name"] not in categorias:
            categorias.append(video["category_name"])
    print("Canales diferentes:", len(canales))
    print("Categorias diferentes:", len(categorias))

# 2. Video con mas visualizaciones
def video_mas_visto():
    mayor_vistas = 0
    titulo = ""
    canal = ""
    for video in videos:
        vistas = numero(video["view_count"])
        if vistas > mayor_vistas:
            mayor_vistas = vistas
            titulo = video["title"]
            canal = video["channel_name"]

    print("\nVIDEO MAS VISTO")
    print("Titulo:", titulo)
    print("Canal:", canal)
    print("Visualizaciones:", mayor_vistas)

# 3. Top 10 videos
def top_videos():
    ordenados = sorted(
        videos,
        key=lambda video: numero(video["view_count"]),
        reverse=True
    )

    print("\nTOP 10 VIDEOS MAS VISTOS")

    # Usamos min() para evitar errores si hay menos de 10 registros
    for i in range(min(10, len(ordenados))):
        video = ordenados[i]
        print(i + 1, "-", video["title"])
        print("Vistas:", numero(video["view_count"]))
        print()

# 4. Analisis de categorias
def analizar_categorias(imprimir=True):
    categorias = {}
    vistas_categorias = {}
    for video in videos:
        categoria = video["category_name"]
        vistas = numero(video["view_count"])
        if categoria in categorias:
            categorias[categoria] += 1
            vistas_categorias[categoria] += vistas
        else:
            categorias[categoria] = 1
            vistas_categorias[categoria] = vistas

    if imprimir:
        print("\nANALISIS DE CATEGORIAS")

        for categoria in categorias:
            print(categoria)
            print("Cantidad de videos:", categorias[categoria])
            print("Total de vistas:", vistas_categorias[categoria])
            print()

    return categorias, vistas_categorias

# 5. Canales con mas videos
def analizar_canales(imprimir=True):
    canales = {}
    for video in videos:
        canal = video["channel_name"]
        if canal in canales:
            canales[canal] += 1
        else:
            canales[canal] = 1
    ordenados = sorted(
        canales.items(),
        key=lambda dato: dato[1],
        reverse=True
    )

    if imprimir:
        print("\nTOP 10 CANALES")

        for i in range(min(10, len(ordenados))):
            print(i + 1, "-", ordenados[i][0])
            print("Cantidad de videos:", ordenados[i][1])

    return ordenados

# Funcion auxiliar para calcular estadisticas, IQR y regresion de likes vs vistas
def calcular_estadisticas_likes():
    likes = []
    vistas = []
    for video in videos:
        if video["like_count"] != "":
            likes.append(numero(video["like_count"]))
            vistas.append(numero(video["view_count"]))
    if len(likes) == 0:
        return None
    r_total = np.corrcoef(likes, vistas)[0][1]

    q1_likes = np.percentile(likes, 25)
    q3_likes = np.percentile(likes, 75)

    q1_vistas = np.percentile(vistas, 25)
    q3_vistas = np.percentile(vistas, 75)

    iqr_likes = q3_likes - q1_likes
    iqr_vistas = q3_vistas - q1_vistas

    limite_likes = q3_likes + 2.5 * iqr_likes
    limite_vistas = q3_vistas + 2.5 * iqr_vistas

    likes_filtrados = []
    vistas_filtradas = []

    for i in range(len(likes)):
        if likes[i] <= limite_likes and vistas[i] <= limite_vistas:
            likes_filtrados.append(likes[i])
            vistas_filtradas.append(vistas[i])

    r_filtrado = np.corrcoef(likes_filtrados, vistas_filtradas)[0][1]

    pendiente1, intercepto1 = np.polyfit(likes, vistas, 1)
    pendiente2, intercepto2 = np.polyfit(likes_filtrados, vistas_filtradas, 1)

    resultados = {
        "likes": likes,
        "vistas": vistas,
        "likes_filtrados": likes_filtrados,
        "vistas_filtradas": vistas_filtradas,
        "r_total": r_total,
        "r_filtrado": r_filtrado,
        "pendiente1": pendiente1,
        "intercepto1": intercepto1,
        "pendiente2": pendiente2,
        "intercepto2": intercepto2
    }

    return resultados


# 6. Relacion entre likes y vistas
def analizar_likes():
    total_likes = 0
    total_vistas = 0
    contador = 0

    for video in videos:
        if video["like_count"] != "":
            likes = numero(video["like_count"])
            vistas = numero(video["view_count"])

            total_likes += likes
            total_vistas += vistas
            contador += 1

    print("\nANALISIS DE LIKES Y VISTAS")

    if contador > 0:
        print("Videos analizados:", contador)
        print("Promedio de likes:", round(total_likes / contador, 2))
        print("Promedio de vistas:", round(total_vistas / contador, 2))

    stats = calcular_estadisticas_likes()
    if stats is not None:
        excluidos = len(stats["likes"]) - len(stats["likes_filtrados"])
        print("Correlacion con todos los videos:", round(stats["r_total"], 4))
        print("Correlacion sin valores atipicos:", round(stats["r_filtrado"], 4))
        print("Registros filtrados:", len(stats["likes_filtrados"]))
        print("Registros excluidos:", excluidos)


# 7. Videos por año
def analizar_anios(imprimir=True):
    anios = {}
    for video in videos:
        anio = video["publish_year"]
        if anio in anios:
            anios[anio] += 1
        else:
            anios[anio] = 1
    if imprimir:
        print("\nVIDEOS POR AÑO")

        for anio in sorted(anios):
            print(anio, ":", anios[anio], "videos")

    return anios
# 8. Graficos
def mostrar_graficos():
    print("\nGENERANDO GRAFICOS...")
    categorias, vistas_categorias = analizar_categorias(imprimir=False)
    # Grafico 1: Cantidad de videos por categoria
    nombres = list(categorias.keys())
    cantidades = list(categorias.values())
    plt.figure(figsize=(11, 6))
    plt.bar(nombres, cantidades)
    plt.title("Cantidad de videos por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Cantidad de videos")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

    # Grafico 2: Visualizaciones por categoria
    nombres = list(vistas_categorias.keys())
    vistas = list(vistas_categorias.values())

    plt.figure(figsize=(11, 6))
    plt.bar(nombres, vistas)
    plt.title("Visualizaciones por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Total de visualizaciones")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

    # Grafico 3: Likes y visualizaciones
    stats = calcular_estadisticas_likes()
    if stats is None:
        print("No hay datos de likes disponibles para generar los graficos.")
        return

    likes = stats["likes"]
    vistas = stats["vistas"]
    likes_filtrados = stats["likes_filtrados"]
    vistas_filtradas = stats["vistas_filtradas"]
    r_total = stats["r_total"]
    r_filtrado = stats["r_filtrado"]
    pendiente1 = stats["pendiente1"]
    intercepto1 = stats["intercepto1"]
    pendiente2 = stats["pendiente2"]
    intercepto2 = stats["intercepto2"]

    x1 = np.array([min(likes), max(likes)])
    y1 = pendiente1 * x1 + intercepto1

    x2 = np.array([min(likes_filtrados), max(likes_filtrados)])
    y2 = pendiente2 * x2 + intercepto2

    # Grafico 3A: Todos los videos
    plt.figure(figsize=(9, 6))
    plt.scatter(likes, vistas, alpha=0.4)
    plt.plot(x1, y1, color="red")

    plt.title("Relación de visualizaciones con likes")
    plt.xlabel("Likes")
    plt.ylabel("Visualizaciones")
    plt.text(0.05, 0.95, f"r = {r_total:.4f}",
             transform=plt.gca().transAxes)

    plt.tight_layout()
    plt.show()

    # Grafico 3B: Videos sin valores atipicos
    plt.figure(figsize=(9, 6))
    plt.scatter(likes_filtrados, vistas_filtradas, alpha=0.4)
    plt.plot(x2, y2, color="red")

    plt.title("Videos sin valores atipicos")
    plt.xlabel("Likes")
    plt.ylabel("Visualizaciones")
    plt.text(0.05, 0.95, f"r = {r_filtrado:.4f}",
             transform=plt.gca().transAxes)

    plt.tight_layout()
    plt.show()

    # Grafico 4: Videos por año
    anios = analizar_anios(imprimir=False)

    fechas = sorted(anios)
    cantidades = []

    for anio in fechas:
        cantidades.append(anios[anio])

    plt.figure(figsize=(10, 5))
    plt.plot(fechas, cantidades, marker="o")
    plt.title("Videos mas vistos segun su año de publicacion")
    plt.xlabel("Año")
    plt.ylabel("Cantidad de videos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Grafico 5: Top 10 canales
    canales = analizar_canales(imprimir=False)
    nombres = []
    cantidades = []

    for i in range(min(10, len(canales))):
        nombres.append(canales[i][0])
        cantidades.append(canales[i][1])

    plt.figure(figsize=(11, 6))
    plt.barh(nombres, cantidades)
    plt.title("Top 10 canales con mas videos")
    plt.xlabel("Cantidad de videos")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


# Menu principal
opcion = 0

while opcion != 9:
    print("\n========== YOUTUBE TRENDS ==========")
    print("1. Informacion general")
    print("2. Video mas visto")
    print("3. Top 10 videos")
    print("4. Analisis de categorias")
    print("5. Top 10 canales")
    print("6. Analisis de likes")
    print("7. Videos por año")
    print("8. Mostrar graficos")
    print("9. Salir")

    entrada = input("Elige una opcion: ")

    if entrada.isdigit():
        opcion = int(entrada)
    else:
        opcion = 0

    if opcion == 1:
        informacion()

    elif opcion == 2:
        video_mas_visto()

    elif opcion == 3:
        top_videos()

    elif opcion == 4:
        analizar_categorias()

    elif opcion == 5:
        analizar_canales()

    elif opcion == 6:
        analizar_likes()

    elif opcion == 7:
        analizar_anios()

    elif opcion == 8:
        mostrar_graficos()

    elif opcion == 9:
        print("Gracias por utilizar YouTube Trends")

    else:
        print("Opcion no valida")
