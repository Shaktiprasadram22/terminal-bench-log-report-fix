You are given an Apache-style access log at `/app/access.log`.

Create `/app/report.json` containing a JSON object with this exact schema:
- `total_requests` (integer): number of non-empty log lines.
- `unique_ips` (integer): number of distinct client IP addresses (first token on each line).
- `top_path` (string): most frequently requested HTTP path from the request field.

Success criteria:
1. `/app/report.json` exists.
2. `/app/report.json` is valid JSON and has exactly the keys `total_requests`, `unique_ips`, and `top_path`.
3. All values are correct for `/app/access.log`.