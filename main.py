"""
This is a simple movie database application."""
import statistics
import random
from datetime import date
from movie_fetcher import fetch_movie_info
from website_generator import generate_website
import matplotlib.pyplot as plt
from storage import movie_storage_sql as storage

FIRST_MOVIE_YEAR = 1888


def prompt_until_valid(message, validator):
    """Prompts the user until they enter a valid input."""
    while True:
        value = validator(input(message))
        if value is not None:
            return value


def validate_yes_no_input(user_input):
    """Validates that the input is either 'y' or 'n'."""
    if user_input.lower() in ['y', 'n']:
        return user_input.lower() == 'y'
    return None


def validate_int_input(user_input, print_message=True):
    """Validates that the input is an integer."""
    try:
        return int(user_input)
    except ValueError:
        if print_message:
            print("Invalid input!")
        return None


def validate_year_input(user_input, print_message=True):
    """Validates that the input is a year between 1880 and the current year."""
    year = validate_int_input(user_input, print_message)
    if year is None:
        return None
    if FIRST_MOVIE_YEAR <= year <= date.today().year:
        return year
    return None


def validate_float_input(user_input, print_message=True):
    """Validates that the input is a float."""
    try:
        return float(user_input) if 0 <= float(user_input) <= 10 else None
    except ValueError:
        if print_message:
            print("Invalid input!")
        return None


def validate_non_empty_input(user_input):
    """Validates that the input is a non-empty string."""
    return user_input.strip() or None


def display_menu_and_collect_input():
    """Displays the menu and collects the user's input."""
    input_message = """
********** My Movies Database **********

Menu:
0. Exit
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating
9. Movies sorted by year
10. Create Rating Histogram
11. Filter movies
12. Generate website

Enter choice (0-12): """
    return prompt_until_valid(input_message, validate_int_input)


def list_movies():
    """Lists all the movies in the database."""
    movies = storage.list_movies()
    print(f"{len(movies)} movies in total")
    for name, data in movies.items():
        print(f'{name} ({data["year"]}): {data["rating"]}')


def create_or_update_movie(is_update):
    """Creates or updates a movie in the database."""
    name = prompt_until_valid("Enter a movie name: ", validate_non_empty_input)
    if not is_update:
        movie_data = fetch_movie_info(name)
        if movie_data:
            name, year, rating, poster_image_url = movie_data
            storage.add_movie(name, year, rating, poster_image_url)
        return

    rating = prompt_until_valid("Enter a rating: ", validate_float_input)
    storage.update_movie(name, rating)


def delete_movie():
    """Deletes a movie from the database."""
    name = input("Enter a movie name to delete: ")
    storage.delete_movie(name)


def movies_stats():
    """Displays statistics about the movies in the database."""
    movies = storage.list_movies()
    if len(movies) == 0:
        print("No movies found!")
        return

    ratings = [movie_data["rating"] for movie_data in movies.values()]
    average = sum(ratings) / len(ratings)
    print(f"The average rating is: {round(average, 1)}.")

    median = statistics.median(ratings)
    print(f"The median rating is: {median}")

    max_rating = max(ratings)
    min_rating = min(ratings)
    best_movies = []
    worst_movies = []
    for name, data in movies.items():
        if data["rating"] == max_rating:
            best_movies.append(f'{name}: {data["rating"]}')
        if data["rating"] == min_rating:
            worst_movies.append(f'{name}: {data["rating"]}')

    print("The best movies are: ")
    for movie in best_movies:
        print(movie)

    print("The worst movies are: ")
    for movie in worst_movies:
        print(movie)


def random_movie():
    """Displays a random movie from the database."""
    movies = storage.list_movies()
    if len(movies) == 0:
        print("No movie exists!")
        return

    print("A random movie for you: ")
    name, data = random.choice(list(movies.items()))
    print(f'{name}: {data["rating"]}')


def search_movie():
    """Searches for a movie in the database."""
    term = prompt_until_valid("Enter a movie name or a part of it: ", validate_non_empty_input).lower()
    movies = storage.list_movies()
    result = []
    for name, data in movies.items():
        if term in name.lower():
            result.append(f'{name}: {data["rating"]}')
    print("Search result:")
    if len(result) == 0:
        print("Nothing found!")
    else:
        for movie in result:
            print(movie)


def show_sorted_movies_by_rating():
    """Displays all movies sorted by rating."""
    movies = storage.list_movies()
    sorted_movies_by_rating = dict(sorted(movies.items(),
                                          key=lambda x: x[1]["rating"],
                                          reverse=True))
    for name, data in sorted_movies_by_rating.items():
        print(f'{name}: {data["rating"]}')


def show_sorted_movies_by_year():
    """Displays all movies sorted by year."""
    latest_first = prompt_until_valid("Show latest first? (y/n): ", validate_yes_no_input)
    movies = storage.list_movies()
    sorted_movies_by_rating = dict(sorted(movies.items(),
                                          key=lambda x: x[1]["year"],
                                          reverse=latest_first))
    for name, data in sorted_movies_by_rating.items():
        print(f'{name} ({data["year"]}): {data["rating"]}')


def create_rating_histogram():
    """Creates a histogram of the ratings."""
    movies = storage.list_movies()
    ratings = [movie_data["rating"] for movie_data in movies.values()]
    plt.hist(ratings)
    file_name = input("Enter a filename to save! ")
    plt.savefig(file_name)
    plt.show()


def show_filtered_movies():
    """Displays all movies filtered by a given criteria."""
    min_rating = validate_float_input(input("Enter minimum rating (leave blank for no minimum rating): "), False)
    start_year = validate_year_input(input("Enter start year (leave blank for no start year): "), False)
    end_year = validate_year_input(input("Enter end year (leave blank for no end year): "), False)
    movies = storage.list_movies()
    filtered_movies = []
    for name, data in movies.items():
        if (min_rating is None or data["rating"] >= min_rating) and \
           (start_year is None or data["year"] >= start_year) and \
           (end_year is None or data["year"] <= end_year):
            filtered_movies.append(f'{name} ({data["year"]}): {data["rating"]}')
    print("Filtered movies:")
    for movie in filtered_movies:
        print(movie)


def main():
    """Main function of the program."""
    while True:
        user_input = display_menu_and_collect_input()
        print(user_input)
        match user_input:
            case 0:
                print("Bye!")
                break
            case 1:
                list_movies()
            case 2:
                create_or_update_movie(False)
            case 3:
                delete_movie()
            case 4:
                create_or_update_movie(True)
            case 5:
                movies_stats()
            case 6:
                random_movie()
            case 7:
                search_movie()
            case 8:
                show_sorted_movies_by_rating()
            case 9:
                show_sorted_movies_by_year()
            case 10:
                create_rating_histogram()
            case 11:
                show_filtered_movies()
            case 12:
                generate_website(storage.list_movies())
            case _:
                print("Invalid choice!")
                continue
        _ = input("\nPress enter to continue")


if __name__ == "__main__":
    main()
