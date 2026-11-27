from dotenv import load_dotenv

from app.database.connection import close_db_connection, get_db_connection
from app.integrations.overfast import get_list_of_heroes


def populate_heroes_table():
    load_dotenv()
    mydb, cursor = get_db_connection()

    try:
        cursor.execute("SELECT hero_name FROM heroes")
        heroes_in_db = {row[0] for row in cursor.fetchall()}
        heroes_in_game = get_list_of_heroes()

        if heroes_in_game is not None:
            missing_hero_list = [
                (hero["key"],)
                for hero in heroes_in_game
                if hero["key"] not in heroes_in_db
            ]

            if missing_hero_list:
                sql = "INSERT IGNORE INTO heroes(hero_name) VALUES(%s)"
                cursor.executemany(sql, missing_hero_list)
                mydb.commit()
        else:
            print("Failed to get hero list from overfast.")

    except Exception:
        mydb.rollback()
        raise
    
    finally:
        close_db_connection(mydb, cursor)