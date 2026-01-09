from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Literal

DATA_FILE = Path("data") / "finanzas.json"
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

MovementType = Literal["ingreso", "gasto"]


@dataclass
class Movement:
    type: MovementType
    amount: float
    description: str
    created_at: str


def _load() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save(data: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def add_movement(movement_type: MovementType, amount: float, description: str) -> None:
    data = _load()
    movement = Movement(
        type=movement_type,
        amount=float(amount),
        description=description.strip(),
        created_at=datetime.now().isoformat(timespec="seconds"),
    )
    data.append(asdict(movement))
    _save(data)


def list_movements() -> list[dict]:
    return _load()


def clear_all() -> None:
    _save([])
