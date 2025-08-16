meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "XD": "Carita riéndose fuerte",
    "SPOILER": "Adelantar una parte de una película.",
    "AFK": "Cuando te ausentas un rato en juegos",
}

while True:
    word = input("Escribe una palabra que no entiendas: ").upper()
    print(meme_dict.keys()) 

    if word in meme_dict.keys():
        print("......................")
        print("Significado:", meme_dict[word])
        print("......................")
    else:
        print("......................")
        print("Sin resultados")
        print("......................")
