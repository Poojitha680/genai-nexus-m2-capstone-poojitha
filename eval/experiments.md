# Retrieval and answer experiments

I evaluated each version using the same 10 supplied questions and the
supplied scorer. The scores below are for the supplied sample set.

| Version | Answers /30 | Sources /10 | Declines /10 | Total /50 |
|---|---:|---:|---:|---:|
| Top three retrieved chunks | 22.5 | 10.0 | 5.0 | 37.5 |
| Added other chunks from the retrieved PDF pages | 26.2 | 10.0 | 5.0 | 41.2 |
| Added instructions for calculations and individual decisions | 30.0 | 10.0 | 10.0 | 50.0 |

## What changed

- Same-page expansion made the session timings available alongside the exam
  timetable notice. S06 then returned both session times.
- The refund question required two facts from the same page. The revised
  instructions asked for a currency calculation when all inputs were
  available. S01 then returned both 50% and Rs 62,500.
- The revised instructions distinguished eligibility to apply from the
  outcome of an individual application. S09 then correctly declined.