Parse the Apache-style access log at `/app/access.log` and write a JSON summary report to `/app/report.json`.

Success criteria:
1. The file `/app/report.json` exists.
2. `/app/report.json` is a JSON object with exactly the keys `total_requests`, `unique_ips`, and `top_path`.
3. The values are correct for `/app/access.log`: `total_requests` is the number of non-empty lines, `unique_ips` is the number of distinct client IP addresses (first field of each line), and `top_path` is the most frequent request path.
