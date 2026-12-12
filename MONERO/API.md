# MONERO (XMR) LAJKTO public API · retired

**Status: retired on 30 November 2026.**

The former endpoints `/pool/xmr-data.php` and `/pool/xmr-api.php` now return **HTTP 410 Gone**, with a JSON status of `retired` and error `pool_retired`. Earlier documentation about mining metrics and HTTP 200 responses describes the former service only.

Do not poll these URLs for mining availability, hashrate, block data or payouts; do not treat HTTP 410 as a temporary error or as zero hashrate. Remove historical XMR connection details from active pool listings.

See [active LAJKTO POOL integrations](../API.md) and [current manifest](../pools.json).
