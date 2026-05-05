from typing import Dict
from app.models.safety import SafetyCheck
from app.schemas.safety import SafetyCheckCreate, SafetyCheckRead

class SafetyService:
    _db: Dict[int, SafetyCheck] = {}
    _id_counter: int = 1

    def create_safety_check(self, check_create: SafetyCheckCreate) -> SafetyCheckRead:
        check = SafetyCheck(
            id=self._id_counter,
            task_id=check_create.task_id,
            inspector=check_create.inspector,
            date=check_create.date,
            status=check_create.status,
            notes=check_create.notes,
        )
        self._db[self._id_counter] = check
        self._id_counter += 1
        return SafetyCheckRead(**check.dict())

    def get_safety_check(self, check_id: int) -> SafetyCheckRead:
        check = self._db.get(check_id)
        if not check:
            raise ValueError("Safety check not found")
        return SafetyCheckRead(**check.dict())
