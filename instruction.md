There is an access log at /app/access.log. Parse it and write a JSON summary report
to /app/report.json.

The report must be a JSON object with exactly these three keys:

1. "total_requests" — the total number of request lines in the log.
2. "unique_ips" — the count of distinct client IP addresses that appear in the log.
3. "top_path" — the request path (e.g. "/index.html") that appears in the most
   requests. If multiple paths are tied for the most requests, use whichever of
   them appears first in the log.

Write valid JSON with no extra keys. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.