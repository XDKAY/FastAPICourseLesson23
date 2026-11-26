from application.src.core.models.user import UserOrmModel

__all__ = ("database", "Database", )


class Database:
    __MODEL = UserOrmModel
    __VAULT: list[__MODEL] = []

    @property
    def vault(self) -> list[UserOrmModel]:
        return self.__VAULT
