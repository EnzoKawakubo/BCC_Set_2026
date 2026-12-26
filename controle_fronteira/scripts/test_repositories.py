from datetime import date
from src.border.infrastructure.database import get_connection
from src.border.models.traveler import Traveler
from src.border.repositories.traveler_repositories import (
    TravelerRepository
)

def main():
    connection = get_connection()

    try:
        repository = TravelerRepository(connection)

        traveler = Traveler(
            traveler_id=None,
            full_name="João da Silva",
            birth_date=date(1990, 4, 15),
            nationality_id=1
        )

        traveler_id = repository.create(traveler)

        print("Viajante cadastrado:", traveler_id)

        result = repository.get_by_id(traveler_id)

        print("Resultado da consulta:")
        print(result)

    finally:
        connection.close()

if __name__ == "__main__":
    main()