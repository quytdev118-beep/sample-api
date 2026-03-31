from typing import Optional


class Player:
    def __init__(
        self,
        id: Optional[str] = None,
        first_name: Optional[str] = None,
        middle_name: Optional[str] = None,
        last_name: Optional[str] = None,
        date_of_birth: Optional[str] = None,
        squad_number: Optional[int] = None,
        position: Optional[str] = None,
        abbr_position: Optional[str] = None,
        team: Optional[str] = None,
        league: Optional[str] = None,
        starting11: Optional[int] = None,
    ):
        self.id = id
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.date_of_birth = date_of_birth
        self.squad_number = squad_number
        self.position = position
        self.abbr_position = abbr_position
        self.team = team
        self.league = league
        self.starting11 = starting11


def create_player_stub(**kwargs) -> Player:
    """
    Factory function for creating a Player test stub.
    Provides sensible defaults but allows overriding any field via kwargs.
    """
    defaults = {
        "id": "b04965e6-a9bb-591f-8f8a-1adcb2c8dc39",
        "first_name": "Emiliano",
        "middle_name": "",
        "last_name": "Martínez",
        "date_of_birth": "1992-09-02T00:00:00.000Z",
        "squad_number": 23,
        "position": "Goalkeeper",
        "abbr_position": "GK",
        "team": "Aston Villa FC",
        "league": "Premier League",
        "starting11": 1,
    }
    
    defaults.update(kwargs)
    return Player(**defaults)


# Keeping these for backward compatibility with existing tests, 
# but new tests should prefer create_player_stub()

def existing_player() -> Player:
    return create_player_stub()


def nonexistent_player() -> Player:
    return create_player_stub(
        id=None,
        first_name="Thiago",
        middle_name="Ezequiel",
        last_name="Almada",
        date_of_birth="2001-04-26T00:00:00.000Z",
        squad_number=16,
        position="Attacking Midfield",
        abbr_position="AM",
        team="Atlanta United FC",
        league="Major League Soccer",
        starting11=0,
    )


def unknown_player() -> Player:
    return create_player_stub(
        id="00000000-0000-0000-0000-000000000000",
        first_name="John",
        middle_name="",
        last_name="Doe",
        squad_number=999,
        position="Lipsum",
        abbr_position="",
        team="",
        league="",
        starting11=0,
    )
