from dataclasses import dataclass


@dataclass
class ResizeJob:
    source: str
    target: str
    width: int
    height: int
    metadata: dict

    def describe(self):
        size_tag = f"{self.width}x{self.height}"
        return f"{self.source} -> {self.target} @ {size_tag}"
