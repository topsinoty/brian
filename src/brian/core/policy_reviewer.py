from dataclasses import dataclass
from typing import Callable

from protocol.reviewer import Reviewer

type Policy = Callable[[str], bool]


@dataclass(frozen=True)
class PolicyReviewer[Data, Information](Reviewer[Data, Information]):
    data_policy: dict[str, Policy]

    def validate(self, data: Data) -> bool:
        for policy, fn in self.data_policy.items():
            if not fn(data):
                return False
        return True
