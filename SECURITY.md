# Security policy

aibridge includes a secret scanner (which never echoes the matched value) and
validated SQLite writes with `trusted_schema=OFF`. Reports about those controls,
or anything that could leak a credential the scanner is meant to catch, are
especially welcome.

## Reporting a vulnerability

Please report privately through this repository's **Security → Report a
vulnerability** tab (GitHub private vulnerability reporting), not a public issue.
I aim to acknowledge within a few days and to fix or explain within 90 days.
