import unittest
from app.services.zero_policy import ProviderGrant, ProviderUnavailable, select_provider

class PolicyTest(unittest.TestCase):
    def test_enabled_grant(self):
        grant = ProviderGrant('tenant-a', 'anthropic', 'approved-model', True, True, True)
        self.assertEqual(select_provider('tenant-a', 'anthropic', [grant], customer_facing=True), grant)
    def test_no_cross_tenant_or_implicit_customer_access(self):
        grant = ProviderGrant('tenant-a', 'openai', 'approved-model', True, True, False)
        for tenant, customer in [('tenant-b', False), ('tenant-a', True)]:
            with self.assertRaises(ProviderUnavailable):
                select_provider(tenant, 'openai', [grant], customer_facing=customer)
    def test_disabled_unapproved_and_ambiguous_fail_closed(self):
        grants = [ProviderGrant('t', 'google', 'm'), ProviderGrant('t', 'google', 'm', True, True, True)]
        for selection in ([], grants[:1], grants):
            with self.assertRaises(ProviderUnavailable):
                select_provider('t', 'google', selection, customer_facing=True)

if __name__ == '__main__': unittest.main()
