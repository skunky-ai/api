"""Zero provider selection. No provider calls or secrets are handled here."""
from dataclasses import dataclass
from typing import Literal

Provider = Literal['anthropic', 'openai', 'google']

@dataclass(frozen=True)
class ProviderGrant:
    tenant_id: str
    provider: Provider
    model: str
    enabled: bool = False
    terms_approved: bool = False
    customer_use_approved: bool = False

class ProviderUnavailable(ValueError):
    pass

def select_provider(tenant_id: str, provider: Provider, grants: list[ProviderGrant], *, customer_facing: bool) -> ProviderGrant:
    """Select an explicitly approved tenant grant; fail closed without fallback."""
    if not tenant_id or provider not in ('anthropic', 'openai', 'google'):
        raise ProviderUnavailable('Provider unavailable')
    matches = [g for g in grants if g.tenant_id == tenant_id and g.provider == provider]
    if len(matches) != 1:
        raise ProviderUnavailable('Provider unavailable')
    grant = matches[0]
    if not grant.model.strip() or not grant.enabled or not grant.terms_approved or (customer_facing and not grant.customer_use_approved):
        raise ProviderUnavailable('Provider unavailable')
    return grant
