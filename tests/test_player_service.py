import pytest
from unittest.mock import AsyncMock, MagicMock
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from services.player_service import (
    create,
    retrieve_all,
    retrieve_by_id,
    retrieve_by_squad_number,
    update_by_squad_number,
    delete_by_squad_number,
)
from models.player_model import PlayerRequestModel
from schemas.player_schema import Player


class TestPlayerService:
    @pytest.fixture
    def mock_session(self) -> AsyncMock:
        return AsyncMock(spec=AsyncSession)

    @pytest.fixture
    def player_request(self) -> PlayerRequestModel:
        return PlayerRequestModel(
            first_name="Lionel",
            last_name="Messi",
            squad_number=10,
            position="Forward",
            team="Inter Miami CF",
            league="MLS",
            starting11=True,
        )

    @pytest.fixture
    def player_orm(self, player_request: PlayerRequestModel) -> Player:
        player = Player(**player_request.model_dump())
        player.id = uuid4()
        return player

    @pytest.mark.anyio
    async def test_create_when_valid_input_should_return_player_object(
        self, mock_session: AsyncMock, player_request: PlayerRequestModel
    ) -> None:
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()

        result = await create(mock_session, player_request)

        assert result is not None
        assert result.first_name == player_request.first_name
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once()

    @pytest.mark.anyio
    async def test_create_when_database_error_occurs_should_return_none(
        self, mock_session: AsyncMock, player_request: PlayerRequestModel
    ) -> None:
        mock_session.commit.side_effect = SQLAlchemyError("Database error")
        mock_session.rollback = AsyncMock()

        result = await create(mock_session, player_request)

        assert result is None
        mock_session.rollback.assert_called_once()

    @pytest.mark.anyio
    async def test_retrieve_all_when_called_should_return_list_of_all_players(
        self, mock_session: AsyncMock, player_orm: Player
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().all.return_value = [player_orm]
        mock_session.execute.return_value = mock_result

        result = await retrieve_all(mock_session)

        assert isinstance(result, list)
        assert len(result) == 1
        assert result[0].id == player_orm.id
        mock_session.execute.assert_called_once()

    @pytest.mark.anyio
    async def test_retrieve_by_id_when_player_exists_should_return_matching_player(
        self, mock_session: AsyncMock, player_orm: Player
    ) -> None:
        mock_session.get.return_value = player_orm
        player_id = player_orm.id

        result = await retrieve_by_id(mock_session, player_id)

        assert result is not None
        assert result.id == player_id
        mock_session.get.assert_called_once_with(Player, player_id)

    @pytest.mark.anyio
    async def test_retrieve_by_id_when_player_not_found_should_return_none(
        self, mock_session: AsyncMock
    ) -> None:
        mock_session.get.return_value = None
        player_id = uuid4()

        result = await retrieve_by_id(mock_session, player_id)

        assert result is None
        mock_session.get.assert_called_once_with(Player, player_id)

    @pytest.mark.anyio
    async def test_retrieve_by_squad_number_when_player_exists_should_return_matching_player(
        self, mock_session: AsyncMock, player_orm: Player
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = player_orm
        mock_session.execute.return_value = mock_result

        result = await retrieve_by_squad_number(mock_session, 10)

        assert result is not None
        assert result.squad_number == 10
        mock_session.execute.assert_called_once()

    @pytest.mark.anyio
    async def test_retrieve_by_squad_number_when_player_not_found_should_return_none(
        self, mock_session: AsyncMock
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = None
        mock_session.execute.return_value = mock_result

        result = await retrieve_by_squad_number(mock_session, 99)

        assert result is None
        mock_session.execute.assert_called_once()

    @pytest.mark.anyio
    async def test_update_by_squad_number_when_player_exists_should_update_and_return_true(
        self,
        mock_session: AsyncMock,
        player_orm: Player,
        player_request: PlayerRequestModel,
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = player_orm
        mock_session.execute.return_value = mock_result
        mock_session.commit = AsyncMock()

        result = await update_by_squad_number(mock_session, 10, player_request)

        assert result is True
        assert player_orm.first_name == player_request.first_name
        mock_session.commit.assert_called_once()

    @pytest.mark.anyio
    async def test_update_by_squad_number_when_player_not_found_should_return_false(
        self, mock_session: AsyncMock, player_request: PlayerRequestModel
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = None
        mock_session.execute.return_value = mock_result

        result = await update_by_squad_number(mock_session, 99, player_request)

        assert result is False
        mock_session.commit.assert_not_called()

    @pytest.mark.anyio
    async def test_update_by_squad_number_when_database_error_occurs_should_return_false(
        self,
        mock_session: AsyncMock,
        player_orm: Player,
        player_request: PlayerRequestModel,
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = player_orm
        mock_session.execute.return_value = mock_result
        mock_session.commit.side_effect = SQLAlchemyError("Database error")
        mock_session.rollback = AsyncMock()

        result = await update_by_squad_number(mock_session, 10, player_request)

        assert result is False
        mock_session.rollback.assert_called_once()

    @pytest.mark.anyio
    async def test_delete_by_squad_number_when_player_exists_should_delete_and_return_true(
        self, mock_session: AsyncMock, player_orm: Player
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = player_orm
        mock_session.execute.return_value = mock_result
        mock_session.delete = AsyncMock()
        mock_session.commit = AsyncMock()

        result = await delete_by_squad_number(mock_session, 10)

        assert result is True
        mock_session.delete.assert_called_once_with(player_orm)
        mock_session.commit.assert_called_once()

    @pytest.mark.anyio
    async def test_delete_by_squad_number_when_player_not_found_should_return_false(
        self, mock_session: AsyncMock
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = None
        mock_session.execute.return_value = mock_result

        result = await delete_by_squad_number(mock_session, 99)

        assert result is False
        mock_session.delete.assert_not_called()

    @pytest.mark.anyio
    async def test_delete_by_squad_number_when_database_error_occurs_should_return_false(
        self, mock_session: AsyncMock, player_orm: Player
    ) -> None:
        mock_result = MagicMock()
        mock_result.scalars().first.return_value = player_orm
        mock_session.execute.return_value = mock_result
        mock_session.commit.side_effect = SQLAlchemyError("Database error")
        mock_session.rollback = AsyncMock()

        result = await delete_by_squad_number(mock_session, 10)

        assert result is False
        mock_session.rollback.assert_called_once()
