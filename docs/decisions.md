# How I decide

When a choice would be hard to undo, I write it down first: what the situation was, what I considered, what I picked and what would make me change my mind. Cauce has [34 of these records](https://github.com/ThiagoDelgado-D/EAP-Ecosystem/tree/main/docs/adr). If one stops being true, I add a dated note saying what changed instead of rewriting it.

Three of them changed the product.

I measured before picking the desktop shell. The plan was Tauri, but once the app had to carry its own server, I built it both ways and timed them on Windows. Electron opened in 1.5 seconds and Tauri in 9. ([ADR-0018](https://github.com/ThiagoDelgado-D/EAP-Ecosystem/blob/main/docs/adr/0018-desktop-client-strategy.md))

The same server works with two databases: PostgreSQL when Cauce is hosted, and an encrypted SQLite file inside the desktop app. ([ADR-0034](https://github.com/ThiagoDelgado-D/EAP-Ecosystem/blob/main/docs/adr/0034-database-engine-per-deployment.md))

Backups had to work for people who have never seen a database file. Cauce makes and checks its own, can copy them to a folder you pick, and a 12-word recovery key brings your data back on a new computer. ([ADR-0035](https://github.com/ThiagoDelgado-D/EAP-Ecosystem/blob/main/docs/adr/0035-desktop-backups-and-restore.md))

Before 1.0 I went through Electron's security recommendations and the OWASP Top 10 one item at a time. The [checklist](https://github.com/ThiagoDelgado-D/EAP-Ecosystem/blob/main/docs/security/desktop-checklist.md) marks each one as done or links the issue that covers it.

[Back to the profile](../readme.md)
