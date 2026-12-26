class DocumentRepository:

    def __init__(self, connection):
        self.connection = connection

    def create(self, document):
        cursor = self.connection.cursor()

        query = """
            INSERT INTO documents (
                traveler_id,
                document_number,
                document_type,
                issue_date,
                expiration_date,
                issuing_country_id
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            document.traveler_id,
            document.document_number,
            document.document_type,
            document.issue_date,
            document.expiration_date,
            document.issuing_country_id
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

    def get_by_traveler(self, traveler_id):
        cursor = self.connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT *
                FROM documents
                WHERE traveler_id = %s
                """,
                (traveler_id,)
            )

            return cursor.fetchall()

        finally:
            cursor.close()
