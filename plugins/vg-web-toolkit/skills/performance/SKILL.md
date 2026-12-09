---
name: performance
description: Audit or optimize measured web performance. Use for slow page loads, Core Web Vitals, Lighthouse or browser traces, bundle weight, images, caching, or network bottlenecks.
license: MIT
metadata:
  author: web-quality-skills
  version: "2.0"
---

# Web Performance

1. Choose the affected page or journey and identify the runtime, build, assets, and existing performance budget. Use the [measurement workflow](references/MEASUREMENT.md) to collect comparable field or lab evidence where available. Record URL, device and network conditions, cache state, and sample size.
2. Identify the observed limit. For LCP trace the resource and its render timing. For CLS inspect the layout shift source. For INP examine representative interactions and the work that delays the next paint. Use browser traces, Lighthouse, and project bundle reports that are already available. With source only, label suspected bottlenecks as hypotheses.
3. Inspect the associated code and resources. Consult the [optimization reference](references/OPTIMIZATION.md) for loading priorities, responsive images, JavaScript, fonts, cache policies, and third-party requests. Use framework-specific performance patterns only when the project's stack supports them.
4. Repeat the same measurements after an authorized change. Give before and after values where available, and distinguish lab results from field evidence. Use the [RUM reference](references/RUM.md) only when production measurement is requested. Changes to telemetry or data collection require user authorization.

[Core Web Vitals](https://web.dev/articles/vitals)
