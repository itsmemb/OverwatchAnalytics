from app.database.connection import close_db_connection, get_db_connection


def load_player_data(stats):
    mydb, cursor = get_db_connection()

    try:
        battletag = stats["player"]["battletag"]
        platform = stats["player"]["platform"]
        collected_at = stats["player"]["collected_at"]

        games_played = stats["general"]["games_played"]
        games_won = stats["general"]["games_won"]
        games_lost = stats["general"]["games_lost"]
        time_played = stats["general"]["time_played"]
        kda = stats["general"]["kda"]

        # get player id and insert into database.
        params = (battletag, platform)

        check_player_exists_sql = """
            SELECT player_id
            FROM players
            WHERE battletag = %s AND platform = %s;
        """

        cursor.execute(check_player_exists_sql, params)
        player = cursor.fetchone()

        # insert player id
        if player is None:
            players_table_insert_sql = """
                INSERT INTO players (battletag, platform)
                VALUES(%s, %s)
            """

            cursor.execute(players_table_insert_sql, params)
            player_id = cursor.lastrowid
        else:
            player_id = player[0]

        # insert into snapshots table
        snapshots_insert_sql = """
            INSERT INTO snapshots (player_id, collected_at, games_played, games_won, games_lost, time_played, kda)
            VALUES(%s, %s, %s, %s, %s, %s, %s);
        """
        params = (player_id, collected_at, games_played, games_won, games_lost, time_played, kda)
        cursor.execute(snapshots_insert_sql, params)

        # get snapshot id that was just put in
        snapshot_id = cursor.lastrowid

        # get heroes in the db
        get_hero_id_sql = """
            SELECT hero_id, hero_name
            FROM heroes;
        """
        cursor.execute(get_hero_id_sql)
        heroes_in_db = {
            hero_name: hero_id
            for [hero_id, hero_name] in cursor.fetchall()
        }

        for hero in stats["heroes"]:
            hero_id = heroes_in_db[hero]

            params = (snapshot_id,
                hero_id,
                stats["heroes"][hero]["games_played"],
                stats["heroes"][hero]["games_won"],
                stats["heroes"][hero]["games_lost"],
                stats["heroes"][hero]["time_played"],
                stats["heroes"][hero]["kda"]
            )

            hero_stats_insert_sql = """
                INSERT INTO hero_stats (snapshot_id, hero_id, games_played, games_won, games_lost, time_played, kda)
                VALUES(%s, %s, %s, %s, %s, %s, %s);
            """
            cursor.execute(hero_stats_insert_sql, params)


        # # insert into hero stats
        # for hero in stats["heroes"]:
        #     get_hero_id_sql = """
        #         SELECT hero_id
        #         FROM heroes
        #         WHERE hero_name = %s;
        #     """
        #     cursor.execute(get_hero_id_sql, (hero,))
        #     hero_row = cursor.fetchone()
        #     if hero_row != None:
        #         hero_id = hero_row[0]
                
        #         params = (snapshot_id,
        #                 hero_id,
        #                 stats["heroes"][hero]["games_played"],
        #                 stats["heroes"][hero]["games_won"],
        #                 stats["heroes"][hero]["games_lost"],
        #                 stats["heroes"][hero]["time_played"],
        #                 stats["heroes"][hero]["kda"]
        #         )
                
        #         hero_stats_insert_sql = """
        #             INSERT INTO hero_stats (snapshot_id, hero_id, games_played, games_won, games_lost, time_played, kda)
        #             VALUES(%s, %s, %s, %s, %s, %s, %s);
        #         """
        #         cursor.execute(hero_stats_insert_sql, params)

        #     else:
        #         raise Exception("Hero not found.")  # noqa: TRY002
            
        mydb.commit()

    except Exception:
        mydb.rollback()
        raise

    finally:
        close_db_connection(mydb, cursor)