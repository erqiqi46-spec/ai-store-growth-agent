# RDS PostgreSQL

Recommended MVP settings:

- Engine: PostgreSQL 16
- Instance: db.t4g.medium for beta
- Storage: gp3, 100GB, autoscaling enabled
- Multi-AZ: disabled for MVP, enabled for production
- Backups: 7-14 days
- Extensions: uuid-ossp, pgcrypto, vector when embeddings are enabled
