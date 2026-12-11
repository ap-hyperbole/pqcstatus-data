# PQC status data

Dated measurements of post-quantum key exchange on AWS API endpoints, and in the runtimes, SDKs and TLS libraries that call them. Source of the pages at [pqcstatus.dev](https://pqcstatus.dev/).

Independent measurements. Not affiliated with, endorsed by or sponsored by Amazon Web Services.

## Files

| Path | Contents |
| --- | --- |
| `runs/<UTC time>.jsonl` | One endpoint run, one line per hostname. Never rewritten. |
| `data/current.json` | Latest endpoint run, with service names and labels |
| `data/runs.json` | Every endpoint run: time, location, OpenSSL version, counts in total and per service |
| `data/timeline.json` | Per hostname: each result with the first and last run that showed it |
| `data/changes.json` | Confirmed changes, newest first |
| `data/runtimes.json`, `data/sdks.json` | Latest check of each runtime, SDK and library, by version |
| `data/sdk-runs.json`, `data/sdk-changes.json` | Client check runs and confirmed changes |
| `data/pq-settings.json` | Post-quantum settings for endpoints that customers own, from AWS documentation |

Updated daily from the files published on the site. The method, the fields and the limits are in [METHOD.md](METHOD.md).

## Licence and citation

Data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). AWS and the names of AWS services are trademarks of Amazon.com, Inc. or its affiliates and are not covered by it. Cite the run:

> PQC status, pqcstatus.dev/aws/run/2026-12-11-0401, run of 11 Dec 2026, 04:01 UTC. CC BY 4.0.

Every run has a permanent page at that form of address: date, then time in UTC.

## Corrections

Open an issue with the hostname or client, the run and the result expected.
