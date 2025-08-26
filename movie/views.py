from django.shortcuts import render
from django.http import HttpResponse
import matplotlib.pyplot as plt   # Para crear gráficos (líneas, barras, etc.)
import matplotlib                 # Librería base de matplotlib
import io                         # Para manejar flujos de datos en memoria (como archivos temporales)
import urllib, base64  

from .models import Movie

# Create your views here.

def home(request):
    #return HttpResponse('<h1>Welcome to the Movie Reviews Home Page</h1>')
    #return render(request, 'home.html')
    #return render(request, 'home.html', {'name': 'Julian Osorio'})
    searchTerm = request.GET.get('searchMovie')
    if searchTerm:
        movies = Movie.objects.filter(title__icontains=searchTerm)
    else:
        movies= Movie.objects.all()
    return render(request, 'home.html' ,{'name': 'Julian Osorio', 'searchTerm': searchTerm, 'movies': movies})

def about(request):
   #return render(request, 'about.html')
    return render(request, 'about.html')

def signup(request):
    email = request.GET.get('email')
    return render(request, 'signup.html', {'email': email})

def statistics_view(request):
    matplotlib.use('Agg')  
    years = Movie.objects.values_list('year', flat=True).distinct().order_by('year')  
    # Obtiene todos los años de las películas

    movie_counts_by_year = {}  # Diccionario para almacenar cantidad de películas por año

    for year in years:
        if year:
            movies_in_year = Movie.objects.filter(year=year)
        else:
            movies_in_year = Movie.objects.filter(year__isnull=True)
            year = "None"

        count = movies_in_year.count()
        movie_counts_by_year[year] = count

    bar_width = 0.5   # Ancho de las barras
    bar_spacing = 0.5 # Separación entre barras
    bar_positions = range(len(movie_counts_by_year))  # Posiciones de las barras
    plt.bar(bar_positions, movie_counts_by_year.values(), width=bar_width, align='center')
    # Personalizar la gráfica
    plt.title('Movies per year')
    plt.xlabel('Year')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, movie_counts_by_year.keys(), rotation=90)
    # Ajustar el espaciado entre las barras
    plt.subplots_adjust(bottom=0.3)
    # Guardar la gráfica en un objeto BytesIO
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()

    # Convertir la gráfica a base64
    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png)
    graphic = graphic.decode('utf-8')

    # Renderizar la plantilla statistics.html con la gráfica
    return render(request, 'statistics.html', {'graphic': graphic})

def statistics_view(request):
    matplotlib.use('Agg')
    # Obtener todas las películas
    all_movies = Movie.objects.all()

    # ===================== #
    #  Gráfico: Movies/year #
    # ===================== #
    movie_counts_by_year = {}

    for movie in all_movies:
        year = movie.year if movie.year else "None"
        if year in movie_counts_by_year:
            movie_counts_by_year[year] += 1
        else:
            movie_counts_by_year[year] = 1

    bar_width = 0.5
    bar_positions = range(len(movie_counts_by_year))

    plt.bar(bar_positions, movie_counts_by_year.values(), width=bar_width, align='center')
    plt.title('Movies per year')
    plt.xlabel('Year')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, movie_counts_by_year.keys(), rotation=90)
    plt.subplots_adjust(bottom=0.3)

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()

    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png).decode('utf-8')

    # ======================== #
    #  Gráfico: Movies/genre   #
    # ======================== #
    movie_counts_by_genre = {}

    for movie in all_movies:
        if movie.genre:  # asumiendo que tu modelo tiene campo genre tipo "Action, Adventure"
            first_genre = movie.genre.split(",")[0].strip()
        else:
            first_genre = "None"

        if first_genre in movie_counts_by_genre:
            movie_counts_by_genre[first_genre] += 1
        else:
            movie_counts_by_genre[first_genre] = 1

    bar_width = 0.5
    bar_positions = range(len(movie_counts_by_genre))

    plt.bar(bar_positions, movie_counts_by_genre.values(), width=bar_width, align='center', color='orange')
    plt.title('Movies per genre')
    plt.xlabel('Genre')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, movie_counts_by_genre.keys(), rotation=90)
    plt.subplots_adjust(bottom=0.3)

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()

    image_png = buffer.getvalue()
    buffer.close()
    graphic_genre = base64.b64encode(image_png).decode('utf-8')

    # Renderizar la plantilla con ambos gráficos
    return render(request, 'statistics.html', {
        'graphic': graphic,
        'graphic_genre': graphic_genre,
    })
