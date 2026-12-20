from dataclasses import asdict, dataclass
import json
from typing import Literal

Status = Literal["owned", "wishlist", "pending", "none"]

@dataclass
class MerchItem:
    source: str
    external_id: str
    title: str
    url: str
    image_url: str = ""
    price: float | None = None
    currency: str = "USD"
    category: str = "unknown"
    cluster_id: str | None = None
    status: Status = "none"

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii = False)

    @classmethod
    def from_dict(cls, data: dict) -> "MerchItem":
        return cls(
            source = str(data["source"]).strip(),
            external_id = str(data["external_id"]).strip(),
            title = str(data["title"]).strip(),
            url = str(data["url"]).strip(),
            image_url = str(data.get("image_url") or "").strip(),
            price = data.get("price"),
            currency = str(data.get("currency") or "USD").strip(),
            category = str(data.get("category") or "unknown").strip(),
            cluster_id = data.get("cluster_id"),
            status = data.get("status", "none"),
        )