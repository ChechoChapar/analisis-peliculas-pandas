peliculas = pd.DataFrame({
    'pelicula_id': [1, 2, 3, 4, 5, 6, 7, 8],
    'titulo': ['Avatar', 'Titanic', 'Avengers: Endgame', 'The Dark Knight', 
               'Inception', 'Forrest Gump', 'The Matrix', 'Pulp Fiction'],
    'año': [2009, 1997, 2019, 2008, 2010, 1994, 1999, 1994],
    'director': ['James Cameron', 'James Cameron', 'Russo Brothers', 'Christopher Nolan',
                'Christopher Nolan', 'Robert Zemeckis', 'Wachowski Sisters', 'Quentin Tarantino'],
    'genero': ['Sci-Fi', 'Romance', 'Action', 'Action', 'Sci-Fi', 'Drama', 'Sci-Fi', 'Crime'],
    'critica_score': [83, 88, 94, 94, 87, 72, 87, 92],
    'publico_score': [82, 69, 90, 89, 91, 95, 85, 96]
})

taquilla = pd.DataFrame({
    'pelicula_id': [1, 2, 3, 4, 5, 6, 7, 8, 9],
    'apertura_fin_semana': [77.0, 28.6, 357.1, 158.4, 62.8, 24.5, 27.8, 9.3, 45.2],
    'primer_mes': [230.0, 87.0, 600.0, 394.0, 160.0, 78.0, 95.0, 107.0, 89.0],
    'recaudacion_total': [2847.4, 2194.4, 2797.8, 1005.0, 836.8, 677.9, 467.2, 214.2, 156.8],
    'presupuesto': [237, 200, 356, 185, 160, 55, 63, 8, 25]
})

actores = pd.DataFrame({
    'actor_id': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'nombre': ['Sam Worthington', 'Leonardo DiCaprio', 'Robert Downey Jr.', 'Christian Bale',
               'Tom Hanks', 'Keanu Reeves', 'John Travolta', 'Scarlett Johansson', 
               'Morgan Freeman', 'Brad Pitt'],
    'edad': [47, 49, 59, 50, 67, 59, 70, 39, 86, 60],
    'oscars_ganados': [0, 1, 0, 0, 2, 0, 0, 0, 0, 1],
    'años_experiencia': [25, 31, 35, 32, 44, 38, 49, 24, 55, 35],
    'sueldo_promedio_millones': [2.5, 25.0, 15.0, 10.0, 20.0, 8.0, 12.0, 18.0, 5.0, 20.0]
})

peliculas_actores = pd.DataFrame({
    'pelicula_id': [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 7, 8, 8, 1, 3],
    'actor_id': [101, 102, 109, 103, 108, 104, 109, 102, 109, 105, 106, 109, 107, 110, 108, 106],
    'papel': ['Protagonista', 'Protagonista', 'Secundario', 'Protagonista', 'Secundario',
              'Protagonista', 'Secundario', 'Protagonista', 'Secundario', 'Protagonista',
              'Protagonista', 'Secundario', 'Protagonista', 'Secundario', 'Secundario', 'Cameo']
})

taquilla_semanal = pd.DataFrame({
    'pelicula_id': [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3],
    'semana': [1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4],
    'recaudacion_semanal': [77.0, 48.2, 32.1, 21.4, 28.6, 35.2, 42.1, 28.8, 357.1, 89.3, 45.2, 23.1],
    'fecha_inicio': pd.to_datetime(['2009-12-18', '2009-12-25', '2010-01-01', '2010-01-08',
                                   '1997-12-19', '1997-12-26', '1998-01-02', '1998-01-09',
                                   '2019-04-26', '2019-05-03', '2019-05-10', '2019-05-17'])
})

print("✅ Datasets creados!")