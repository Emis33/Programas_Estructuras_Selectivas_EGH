consulta = input("Ingrese el nombre del álbum de Bad Bunny que desea conocer: ").lower()

match consulta:
    case "x100pre":
        info = """X 100PRE (2018)
• Primer álbum de estudio de Bad Bunny.
• Mezcla reguetón, trap y pop latino.
• Incluye éxitos como 'Estamos Bien', 'Ni Bien Ni Mal' y 'Mía'.
• Marcó el inicio de su carrera como uno de los artistas más importantes del género."""

    case "oasis":
        info = """OASIS (2019)
• Álbum colaborativo con J Balvin.
• Contiene 8 canciones y combina reguetón, trap y ritmos latinos.
• Destacan 'La Canción', 'Qué Pretendes' y 'Un Peso'.
• Fue uno de los álbumes latinos más exitosos de 2019."""

    case "yhlqmdlg":
        info = """YHLQMDLG (2020)
• Significa 'Yo Hago Lo Que Me Da La Gana'.
• Rinde homenaje al reguetón clásico con sonidos modernos.
• Incluye éxitos como 'Safaera', 'La Difícil' y 'Si Veo a Tu Mamá'.
• Es considerado uno de los mejores álbumes de música urbana."""

    case "el ultimo tour del mundo":
        info = """EL ÚLTIMO TOUR DEL MUNDO (2020)
• Primer álbum de trap en español en alcanzar el número 1 en Billboard 200.
• Mezcla reguetón, trap, rock y música experimental.
• Contiene éxitos como 'DÁKITI', 'LA NOCHE DE ANOCHE' y 'TE MUDASTE'.
• Refleja la evolución artística de Bad Bunny y su versatilidad musical."""

    case "un verano sin ti":
        info = """UN VERANO SIN TI (2022)
• Álbum que captura la esencia del verano con ritmos alegres y tropicales.
• Incluye colaboraciones con artistas como Rauw Alejandro y Jhay Cortez.
• Destacan canciones como 'Moscow Mule', 'Tití Me Preguntó' y 'Me Porto Bonito'.
• Fue uno de los álbumes más exitosos de 2022."""

    case "debi tirar mas fotos":
        info = """DEBÍ TIRAR MÁS FOTOS (2025)
• Álbum inspirado en la cultura y las tradiciones de Puerto Rico.
• Fusiona reguetón con salsa, plena y otros ritmos caribeños.
• Sus letras hablan de identidad, nostalgia y recuerdos.
• Es uno de sus proyectos más personales y culturales."""

    case _:
        info = "No se encontró información sobre ese álbum."
print("La información del álbum es la siguiente:\n")
print(info)