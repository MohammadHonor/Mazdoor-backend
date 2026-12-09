from typing import Optional
class UserFilterParams:
    def __init__(
        self,
        role:Optional[str],
        name:Optional[str]=None,
        skill:Optional[str] = None,
        is_active:bool | None = None
        ):
        self.name = name
        self.role = role
        self.skill = skill
        self.is_active = is_active
        