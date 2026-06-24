\# Access Log Report



Read the Apache-style access log at `/app/access.log` and create a JSON report at `/app/report.json`.



\## Success criteria



1\. Create `/app/report.json`.

2\. The file must contain valid JSON.

3\. The JSON object must contain exactly these keys:

&#x20;  - `total\_requests`

&#x20;  - `unique\_ips`

&#x20;  - `top\_path`

4\. `total\_requests` must equal the number of non-empty log lines in `/app/access.log`.

5\. `unique\_ips` must equal the number of distinct client IP addresses in `/app/access.log`.

6\. `top\_path` must equal the most frequently requested path in `/app/access.log`.

