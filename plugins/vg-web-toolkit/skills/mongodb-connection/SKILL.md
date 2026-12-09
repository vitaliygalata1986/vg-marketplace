---
name: mongodb-connection
description: Configure or troubleshoot MongoDB client reuse, connection pools, timeouts, or connection errors. Use when a project uses MongoDB and the work affects how its driver connects or manages connections.
license: Apache-2.0
metadata:
  version: "1.1.0"
  labelText: "Optimize MongoDB client connections and pools."
---

# MongoDB Connection Optimizer

> Modified for VG Web Toolkit to replace fixed tuning presets with driver- and workload-specific guidance.

1. Identify the driver version, runtime, deployment topology, app instance count, connection limits, concurrency, and whether failures occur during selection, connection, queueing, or execution. Use existing configuration, sanitized error names, and authorized metrics. Keep connection strings and credentials out of output.
2. Reuse the client across requests where the runtime permits it. In long-running services, initialize it through the application's normal startup path and close it during orderly shutdown. In serverless workloads, reuse it across warm invocations when supported and account for concurrent instances.
3. Size pools against measured concurrency and total sockets across clients and servers, including monitoring connections when the driver opens them. Choose minimum pool size, idle timeout, and queue timeout based on churn, request deadlines, and capacity. Check driver defaults before overriding options.
4. Diagnose DNS, TLS, authentication, or network problems from the relevant error and configuration. For pool saturation, check queue time and server load before increasing the pool. Keep retries bounded by the application's request deadline and its write semantics.
5. Verify under representative load in a safe environment. Compare latency, waiting operations, connection creation rate, and server utilization before and after a change. Use the [monitoring guide](references/monitoring-guide.md) for metrics and the docs for the project's actual driver.

[MongoDB Node.js driver connection pools](https://www.mongodb.com/docs/drivers/node/current/connect/connection-options/connection-pools/)
