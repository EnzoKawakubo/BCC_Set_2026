from border.models.traveler import Traveler

class TravelerRepositories:

    def __init__(self, connection):
        self.connection = connection

    def create(self, traveler: Traveler):
        cursor = self.connection.cursor()

        query = """
            INSERT INTO travelers
            (full_name, birth_date, nationality_id)
            VALUES (%s, %s, %s)
        """

        values = (
            traveler.full_name,
            traveler.birth_date,
            traveler.nationality_id
        )

        try:
            cursor.execute(query, values)
            self.connection.commit()

            return cursor.lastrowid

        except Exception:
            self.connection.rollback()
            raise

        finally:
            cursor.close()

    def get_all(self):
        cursor = self.connection.cursor(dictionary=True)

        try:
            cursor.execute(
                "SELECT * FROM travelers ORDER BY traveler_id"
            )
            return cursor.fetchall()

        finally:
            cursor.close()

    def get_by_id(self, traveler_id: int):
        cursor = self.connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT * FROM travelers
                WHERE traveler_id = %s
                """,
                (traveler_id,)
            )

            return cursor.fetchone()

        finally:
            cursor.close()

    def delete(self, traveler_id: int):
        cursor = self.connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM travelers
                WHERE traveler_id = %s
                """,
                (traveler_id,)
            )

            self.connection.commit()
            return cursor.rowcount > 0

        except Exception:
            self.connection.rollback()
            raise

        finally:
            cursor.close()