"""The model providers that may get Receipt data (EXT-09). Any other provider or model is refused.

This is the table "Recorded providers" of ADR 14 (docs/adr/0014-image-retention-and-privacy.md). A test compares the two.
A row is added here only after ADR 9 has chosen the model and ADR 14 records its terms. No setting can add one.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class RecordedProvider:
    provider: str
    model: str  # the exact identifier in the configuration, `<provider>/<dated model>`
    endpoint: str  # the only address that calls go to, so an environment variable cannot redirect them
    trains_on_inputs: bool
    retention: str  # how long the provider keeps inputs
    terms: str  # the link that ADR 14 cites

    def __post_init__(self) -> None:
        if self.trains_on_inputs:
            raise ValueError(f"{self.model}: the terms must exclude training on the inputs")
        for name in ("provider", "model", "endpoint", "retention", "terms"):
            if not getattr(self, name).strip():
                raise ValueError(f"{self.model}: {name} is not recorded")


RECORDED_PROVIDERS: tuple[RecordedProvider, ...] = ()


class ProviderNotRecorded(ValueError):
    """The configuration names a provider or model that ADR 14 does not list."""


def require_recorded(model: str) -> RecordedProvider:
    """The recorded entry of exactly this model. Raises ProviderNotRecorded for any other."""
    for entry in RECORDED_PROVIDERS:
        if entry.model == model:
            return entry
    raise ProviderNotRecorded(
        f"{model!r} is not a recorded provider and model (ADR 14, EXT-09), so no Receipt data may be sent to it"
    )
