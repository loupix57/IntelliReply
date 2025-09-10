from pathlib import Path
from typing import Optional

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from core.storage.models import Base


def get_default_db_path() -> Path:
    base = Path.home() / ".intellireply"
    base.mkdir(parents=True, exist_ok=True)
    return base / "ivr.db"


class Database:
    def __init__(self, url: Optional[str] = None) -> None:
        if url is None:
            db_path = get_default_db_path()
            url = f"sqlite:///{db_path.as_posix()}"
        self.engine = create_engine(url, future=True)
        self.SessionLocal: sessionmaker[Session] = sessionmaker(bind=self.engine, expire_on_commit=False, future=True)

    def init_schema(self) -> None:
        Base.metadata.create_all(self.engine)

    def session(self) -> Session:
        return self.SessionLocal()

