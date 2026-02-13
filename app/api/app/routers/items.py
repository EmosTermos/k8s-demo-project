import time
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/items", tags=["items"])

_FAKE_DB = {
    "1": {"id": "1", "name": "keyboard"},
    "2": {"id": "2", "name": "mouse"},
}


@router.get("/{item_id}")
def get_item(item_id: str, slow_ms: int = 0):
    if slow_ms:
        time.sleep(slow_ms / 1000.0)

    item = _FAKE_DB.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item