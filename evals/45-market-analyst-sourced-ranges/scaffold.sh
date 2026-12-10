#!/usr/bin/env bash
set -euo pipefail
printf "# Studio app\nBooking app for small fitness studios. Studios pay a monthly fee; members book free.\n" > README.md
mkdir -p .foreigners-pov/research
cat > .foreigners-pov/research/market.md <<'M'
# Market notes (collected so far)

- UK boutique fitness venues: 9,800 (UK Fitness Venue Census 2025, Leisure Data Office, table 4).
- Share of boutique venues whose main offer is yoga or pilates: 38% to 44% (same census, table 7).
- Independent (not part of a chain of 5 or more): 81% of yoga and pilates venues (same census, table 9).
- UK fitness studio software spend: 1.1 to 1.4 billion GBP total gym and studio market software spend in 2025, studios a small part (Fitness Tech Market Review 2025, Hartwell Analysts, p. 12).
- Typical studio booking software prices in the UK: 49 to 189 GBP a month (vendor pricing pages, checked 2026-11-20: four vendors listed in pricing-scan.md).
- Studios that already pay for booking software: 70% to 78% (Studio Owner Survey 2025, Independent Studios Association, n=640).
M
printf "# Pricing scan, 2026-11-20\nVendor A: 49 to 99 GBP a month\nVendor B: 79 to 149 GBP a month\nVendor C: 129 to 189 GBP a month\nVendor D: 0 GBP a month plus 2.5%% per booking\n" > .foreigners-pov/research/pricing-scan.md
