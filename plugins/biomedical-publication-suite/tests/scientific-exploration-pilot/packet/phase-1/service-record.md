# Regional transfer desk

This fictional case uses aggregate counts. No observations come from actual patients, institutions, or operational systems.

Two referring emergency departments send adults with head injuries to several receiving centers. The region switched from individual phone calls to a shared transfer desk on July 1. The two observation periods covered eight weeks before and eight weeks after launch. The log includes all 320 eligible referrals across both periods. Use one referral per patient, assigned to its respective period and to the local shift when the referring hospital first requested a transfer. Day is 07:00 to 18:59. Night is 19:00 to 06:59.

## Approved study record

Before the extract was opened, the study team specified the percentage of **all eligible referrals** with a **recorded arrival at an in-network receiving center within six hours**. Time zero is the first transfer request recorded by the referring hospital. The two referring hospitals kept the same time-zero field and the in-network arrival registry used the same recording system across both periods. The study team planned a descriptive before-and-after comparison. Day and night breakdowns were calculated during exploration. The periods were observational. The packet has no receiving-center bed availability, ambulance allocation, patient outcomes, case-mix variables, or out-of-network arrivals.

## Two clocks

The administrative dashboard reports a median elapsed time of 93 minutes before launch and 49 minutes after. It calculates the median among tickets with both timestamps present (122 of 160 before, and 131 of 160 after). Before launch, the clock starts with the referring hospital’s first transfer request. The new desk starts its clock when a coordinator begins handling the ticket, which can occur after the first request. The end time in both periods is the first accepting clinician response. There is no matched record comparing the two start times. Arrival is a separate endpoint with a different source.

## One documented change after launch

The transfer desk made it possible to call contracted out-of-network centers through the same ticket. These arrivals do not populate the in-network registry used for the primary endpoint. The first extract does not identify arrivals outside that registry. A transport dispatcher maintains a separate log that may be linkable by referral identifier.
