---
name: ponytail
description: Use the smallest complete solution for implementation, debugging and code review.
license: MIT
---

# Ponytail

Read the affected code and callers first. Use the existing implementation or a standard library feature if it meets the full request. Prefer deleting unnecessary code to adding a wrapper. Add a dependency only when the existing stack cannot solve the problem simply.

Preserve public contracts, data, access controls and error handling. Follow the change through its normal entry point. Add a focused regression check for security-sensitive or nontrivial behavior. Report actual verification and relevant limits.
