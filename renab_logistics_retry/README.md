# Renab's Logistics Optimization - Trader Retry Fix 0.10

For X4 8.00 with V1024 Logistics Optimization 1.08 (ws_3496466928).
Extract the renab_logistics_retry folder into the game's extensions directory.
Restart X4 and check that both extensions are enabled before loading your save.

The original mod passes two minimum waits when a station trader finds no offers.
This patch renames the second one to Max, restoring a 15–30 second retry.
It changes no prices, orders, or save data. It runs no background scripts.

Existing pilots can retain the old indefinite wait. For each affected idle ship,
remove its assignment, let the old behaviour end, then assign Trade for Commander
to the same station. Check for a new search, reservation, or completed trade.
An unsuccessful search can still be normal when there are no offers.

Disable this extension if a later upstream release corrects the duplicate Min.
To uninstall, exit X4 and remove only the renab_logistics_retry folder.
