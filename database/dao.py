from database.DB_connect import DBConnect
from model.airport import Airport
from model.collegamento import Collegamento


class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodi(n_voli):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a.STATE AS stato
                    FROM flights f, airports a 
                    WHERE f.ORIGIN_AIRPORT_ID = a.ID 
                    GROUP BY a.STATE 
                    HAVING COUNT(*) >= %s
                    ORDER BY a.STATE """

        cursor.execute(query, (n_voli, ))

        for row in cursor:
            result.append(row["stato"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_archi():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a1.STATE AS S1, a2.STATE AS S2, COUNT(*) AS num_voli
                    FROM airports a1, airports a2, flights f
                    WHERE a1.ID = f.ORIGIN_AIRPORT_ID AND
                          a2.ID = f.DESTINATION_AIRPORT_ID AND 
                          a1.STATE <> a2.STATE 
                    GROUP BY S1, S2 
                    """

        cursor.execute(query)

        for row in cursor:
            collegamento = Collegamento(**row)
            result.append(collegamento)

        cursor.close()
        conn.close()
        return result