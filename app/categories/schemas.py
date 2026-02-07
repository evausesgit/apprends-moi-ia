import uuid

from pydantic import BaseModel


class CategoryRead(BaseModel):
    id: uuid.UUID
    name: str
    slug: str
    description: str | None = None
    icon: str | None = None
    display_order: int

    model_config = {"from_attributes": True}
