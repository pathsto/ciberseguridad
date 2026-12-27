---
original: c020d334a948
---
# The workshop's report

Fictional case. A cooperative bicycle workshop keeps files in AWS. They asked an assistant for a report on one day, 11 May 2027. The report was written for this class: it is tidy and sounds confident. **Three of the nine statements are wrong.** Here “wrong” means one of two things: a field contradicts it, or it states as certain something this log doesn't let you know.

What is known about the log:

- It has **all** the configuration requests of that day, accepted or rejected.
- Reads of `taller-ejemplo-clientes` (customers) were recorded all day. Those of `taller-ejemplo-fotos` (photos) were not being recorded when the day started.
- `taller-ejemplo-fotos` has photos for display; `taller-ejemplo-clientes`, the customer list.
- All the times are in UTC.

| Event | Time | Who | From | Request | `errorCode` |
| --- | --- | --- | --- | --- | --- |
| t-03 | 08:10:22 | `assumed-role/turnos/servidor` | 198.51.100.60 | `GetObject`: reads `taller-ejemplo-clientes/2027.csv` | |
| t-07 | 09:00:15 | `user/lucio` | 203.0.113.50 | `AssumeRole`: role `publicar` (publish), session `lucio` | |
| t-02 | 09:04:40 | `assumed-role/publicar/lucio` | 203.0.113.50 | `PutBucketPolicy` on `taller-ejemplo-fotos`: anyone can read | |
| t-05 | 10:30:05 | `assumed-role/galeria/servidor` | 198.51.100.60 | `AssumeRole`: role `publicar`, session `galeria` (gallery) | |
| t-08 | 10:33:12 | `assumed-role/publicar/galeria` | 198.51.100.60 | `PutBucketPolicy` on `taller-ejemplo-clientes`: anyone can read | `AccessDenied` |
| t-01 | 10:34:02 | `assumed-role/publicar/galeria` | 198.51.100.60 | `StopLogging`: stop the log | `AccessDenied` |
| t-06 | 11:45:30 | no account (`accountId: anonymous`) | 192.0.2.140 | `GetObject`: reads `taller-ejemplo-clientes/2027.csv` | `AccessDenied` |
| t-04 | 15:20:00 | `user/marina` | 203.0.113.50 | `PutEventSelectors`: record reads of `taller-ejemplo-clientes` and `taller-ejemplo-fotos` | |

> **Report**
>
> 1. At 09:04:40, the session `lucio` of the role `publicar` left a new policy on `taller-ejemplo-fotos`.
> 2. The 10:33:12 request on `taller-ejemplo-clientes` didn't change that bucket's policy.
> 3. The log was stopped at 10:34:02, by a request from the session `galeria`.
> 4. At 11:45:30, someone with no account asked for the customer list and didn't receive it.
> 5. Between 09:04:40 and 15:20:00, nobody without an account opened a photo: no request appears.
> 6. The role `publicar` was taken twice that day, from two different addresses.
> 7. Lucio, who uses the role `publicar`, requested the change rejected at 10:33:12.
> 8. With this log it can't be known which person made the 11:45:30 request.
> 9. The 15:20:00 request left the reads of `taller-ejemplo-fotos` selected as well.

For each statement you mark, write **the event and the field that refute it, or the information that is missing**, **why**, and **how you would write it properly**. For the others, which field supports them.

Decide on paper first. Then look for **the smallest proof** of each error: the whole event that shows it. It is in the lab's `taller/` (workshop) folder. For example, for number 1:

```sh
python3 registro.py ver taller t-02
```
