dic_meme = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Es risa exagerada",
            "FANDOM": "Es la comunidad de algna serie, pelicula, tiktoker o persona",
            "RANDOM": "Algo raro o poco comun",
            "CRUSH": "Es la persona que le gusta a la persona que le gusta",
            "NV": "Novio o novia"
            }

duda = input("escribe la palabra qu noentiendas!(en mayusculas)")

if duda in dic_meme.keys():
    print(dic_meme[duda])

else:
    print("esa palabra aun no esta en la base de datos!")
