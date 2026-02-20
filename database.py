import sqlite3

CREATE_GAMES_TABLE = """
CREATE TABLE IF NOT EXISTS games (
    id INTEGER PRIMARY KEY,
    title TEXT,
    platform TEXT,
    rating INTEGER
);
"""

INSERT_GAME = "INSERT INTO games(title, platform, rating) VALUES (?, ?, ?);"
GET_GAMES_BY_RATING_RANGE = "SELECT * FROM games WHERE rating BETWEEN ? AND ?;"
DELETE_GAME_BY_TITLE = "DELETE FROM games WHERE title = ?;"
DELETE_GAME_BY_ID = "DELETE FROM games WHERE id = ?;"
GET_ALL_GAMES = "SELECT * FROM games;"
GET_GAME_BY_TITLE = "SELECT * FROM games WHERE title = ?;"
GET_TOP_RATED_VERSION = """
SELECT * FROM games
WHERE title = ?
ORDER BY rating DESC
LIMIT 1;
"""

def connect():
    return sqlite3.connect("games.db")

def create_tables(connection):
    with connection:
        connection.execute(CREATE_GAMES_TABLE)

def add_game(connection, title, platform, rating):
    with connection:
        connection.execute(INSERT_GAME, (title, platform, rating))

def get_all_games(connection):
    with connection:
        return connection.execute(GET_ALL_GAMES).fetchall()

def get_games_by_title(connection, title):
    with connection:
        cursor = connection.execute(GET_GAME_BY_TITLE, (title,))
        return cursor.fetchall()

def get_top_rated_version(connection, title):
    with connection:
        return connection.execute(GET_TOP_RATED_VERSION, (title,)).fetchone()

def get_games_by_rating_range(connection, min_rating, max_rating):
    with connection:
        return connection.execute(GET_GAMES_BY_RATING_RANGE, (min_rating, max_rating)).fetchall()


def delete_game_by_title(connection, title):
    with connection:
        cursor = connection.execute(DELETE_GAME_BY_TITLE, (title,))
        return cursor.rowcount

def delete_game_by_id(connection, game_id):
    with connection:
        cursor = connection.execute(DELETE_GAME_BY_ID, (game_id,))
        return cursor.rowcount

def get_all_games_sorted(connection, column, order):
    # Very basic safety: only allow valid columns and orders
    if column not in ["id", "title", "rating"]:
        column = "id"
    if order.upper() not in ["ASC", "DESC"]:
        order = "ASC"
    query = f"SELECT * FROM games ORDER BY {column} {order};"
    with connection:
        return connection.execute(query).fetchall()