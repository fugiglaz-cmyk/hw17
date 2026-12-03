# Task 4 — Ticket Booking

Install dependencies and run `pytest -v`. Tests demonstrate Mock, MagicMock, patch, side_effect and AsyncMock. TDD practice: copy the tests first, run them against a stub, then implement `TicketService`.

This is an educational mock: real payment cancellation would require an explicit refund/void API and idempotency keys; the sample rolls back ticket inventory and resets its simulated paid flag, but cannot reverse a real payment.
