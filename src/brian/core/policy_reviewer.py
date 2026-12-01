from dataclasses import dataclass, field
from typing import Callable

from brian.protocol.reviewer import Reviewer

type Policy = Callable[[str], bool]


@dataclass(frozen=True)
class PolicyReviewer[Data, Information](Reviewer[Data, Information]):
    data_policy: dict[str, Policy] = field(default_factory=dict)
    information_policy: dict[str, Policy] = field(default_factory=dict)

    def validate(self, data: Data) -> bool:
        for policy, fn in self.data_policy.items():
            if not fn(data):
                return False
        return True

    def review(self, information: Information) -> bool:
        for policy, fn in self.information_policy.items():
            if not fn(information):
                return False
        return True
