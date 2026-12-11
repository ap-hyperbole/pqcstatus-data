# Method

The full method is at [pqcstatus.dev/aws/method](https://pqcstatus.dev/aws/method).

## Endpoints

Hostnames come from the endpoint list in botocore, each checked in DNS. Every hostname is tested once a day from one location with `openssl s_client`. No credentials are used and no API call is made.

| Offer | Attempts | Groups offered |
| --- | --- | --- |
| A | 5 | `*X25519MLKEM768:*X25519:P-256:P-384` |
| B | 1 | `X25519:P-256:P-384` |
| C | 1 | `P-384` |
| E | 1 | `*X25519MLKEM768:SecP256r1MLKEM768:SecP384r1MLKEM1024` |

| `status` | Meaning |
| --- | --- |
| `Hybrid` | Offer A agreed a post-quantum hybrid group on every attempt |
| `Mixed` | On some attempts |
| `Hybrid when requested` | On no attempt, but offer E was accepted |
| `No hybrid` | On no attempt, and offer E was declined |
| `Classical only` | On no attempt, and offer E was not made or got no answer. Support unknown |
| `Unreachable` | No handshake completed |

| Field in `runs/` | Meaning |
| --- | --- |
| `hybrid_attempts`, `attempts` | Attempts of offer A that agreed a post-quantum group, and attempts made |
| `group` | Group agreed for offer A |
| `fallback` | Group agreed for offer B |
| `hybrid_only` | Answer to offer E: `accepted`, `declined`, `no answer`, or null when the offer was not made |
| `p384` | Whether offer C was accepted |
| `leaf_key` | Key type of the server certificate |

A change is confirmed when two runs in a row agree.

## Clients

Each runtime, SDK or library connects to a capture server that records the groups in its ClientHello. Checks run in public container images on Linux.

## Limits

- One test location at a time, given as a country code per run. Results can differ by location.
- Runs before `2026-12-10T124815Z` have no offer E.
- Endpoints that customers own are not tested.
- A result describes the key exchange only, not certificates or signatures.
