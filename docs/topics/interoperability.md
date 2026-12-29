---
title: Interoperability
description: How GP Connect routes a request, why integrated care records are difficult and how clinical systems share calculations and audit data.
---

# Interoperability

How does one clinical system find the right GP practice and ask its software for a record? [My illustrated GP Connect introduction](../blog/posts/eli5-how-gp-connect-works.md) follows that journey in 2018.

<img src="/blog/eli5-how-gp-connect-works/gp-connect.webp" width="820" height="461" alt="My whiteboard sketch of a GP Connect request via the demographics and directory services and the Spine Security Proxy">

## What travels between systems?

- **Messages.** The [Messaging Implementation Manual](../blog/posts/the-nhs-npfit-messaging-implementation-manual-mim.md) is a route into the specifications behind the NHS National Programme for IT.
- **Records.** [Why is integrated care so hard?](../presentations/2020/icic-integrated-care-apis.md) looks at the limits of bringing records together.
- **Audit data.** The [Epilepsy12 platform](../presentations/2022/about-the-rcpch-audit-engine-epilepsy12.md) lets hospital systems submit data through an API.
- **Calculations.** With [Digital Growth Charts](../projects/rcpch-digital-growth-charts.md), different systems can ask the same service to calculate a centile.

See [NHS infrastructure](nhs-infrastructure.md) for authentication and [digital health policy](digital-health-policy.md) for who should control access.
