"""
This module generate a website to show the given movies
"""
TITLE_PLACEHOLDER = '__TEMPLATE_TITLE__'
MOVIES_PLACEHOLDER = '__TEMPLATE_MOVIE_GRID__'

def generate_website(movies):
    """Generate a website to show the given movies"""
    movies_html_string = ''
    for name, data in movies.items():
        movies_html_string += '<li>\n'
        movies_html_string += '<div class="movie">\n'
        movies_html_string += f'<img class="movie-poster" src="{data["poster_image_url"]}">\n'
        movies_html_string += f'<div class="movie-title">{name}</div>\n'
        movies_html_string += f'<div class="movie-year">{data["year"]}</div>\n'
        movies_html_string += '</div>\n'
        movies_html_string += '</li>\n'

    with open('templates/index_template.html', 'r') as handle:
        movies_html = handle.read()

    movies_html = movies_html.replace(TITLE_PLACEHOLDER, 'My favourite movies')
    movies_html = movies_html.replace(MOVIES_PLACEHOLDER, movies_html_string)

    with open('templates/index.html', 'w') as handle:
        handle.write(movies_html)
        print('Website was generated successfully.')
