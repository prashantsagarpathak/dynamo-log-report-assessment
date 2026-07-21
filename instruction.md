Analyze the Apache-style access log at /app/access.log and save the results as a JSON object at /app/report.json.

The task is complete when:

1. /app/report.json exists and contains valid JSON.
2. The JSON object contains exactly the fields "total_requests", "unique_ips", and "top_path".
3. "total_requests" is the number of non-empty records in /app/access.log.
4. "unique_ips" is the number of distinct client IP addresses in the log.
5. "top_path" is the most frequently requested path in the log.
