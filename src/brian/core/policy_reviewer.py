from dataclasses import dataclass, field
from typing import Callable

from brian.model.information import Information
from brian.protocol.reviewer import Reviewer

type Policy[Subject] = Callable[[Subject], bool]


@dataclass(frozen=True)
class PolicyReviewer[Data](Reviewer[Data]):
    data_policy: dict[str, Policy[Data]] = field(default_factory=dict)
    information_policy: dict[str, Policy[Information]] = field(default_factory=dict)

    def validate(self, data: Data) -> bool:
        for fn in self.data_policy.values():
            if not fn(data):
                return False
        return True

    def review(self, information: Information) -> bool:
        for fn in self.information_policy.values():
            if not fn(information):
                return False
        return True
