# Posted: X, Windows support and Claude Code plugin (2026-11-27)

Platform: X. Posted 2026-11-27 (URL not recorded yet).
Source: docs/PROGRESS.md entries 2026-11-25 and 2026-11-27; docs/DECISIONS.md rows 3, 4, 5, 6.
Variants: none. Assets: none.
Privacy gate: passed 2026-11-27 (posted).

---

עדכנתי את כלי התמלול הלוקאלי שלי (audio_transcriber): מעכשיו הוא לא רק למק, והוא גם פלאגין ל-Claude Code.

למי שלא מכיר: תמלול מקומי בעברית ובאנגלית עם הפרדת דוברים, בחינם ולגמרי על המחשב שלכם. שום הקלטה לא עולה לענן.

מה חדש:

עכשיו עובד גם על ווינדוס, לא רק Apple Silicon (יש גם תמיכה בלינוקס, עוד לא הרצתי שם בפועל). יש תמיכה ב-GPU של NVIDIA וגם הרצה על CPU. שיחה של 28 דקות בעברית התמללה אצלי על RTX 4090 בפחות משתי דקות, כולל הפרדת דוברים.

ומאחר ואני אוהב שמעבר לקוד קלוד מודע לכל מה שקורה מסביב בפרוייקט כולל מיילים ושיחות, אז הפכתי אותו גם לפלאגין ל Claude Code בעזרת הפקודה:
 /transcribe 
ישר מתוך קלוד קוד כך שהוא מתמלל ואם אומרים לו מיד קורא ומיישם מה שצריך בפרוייקט.

בברירת מחדל התמלול נשאר לגמרי על המחשב (כולל חלון מקומי לתת שמות לדוברים).

התקנה ב-Claude Code:
/plugin marketplace add razamit/audio_transcriber
/plugin install audio-transcriber@audio-transcriber

הרצה:
/transcribe path/to/call.m4a

הקוד בגיטהאב:

---

Posted as a single Hebrew post on X with the GitHub repository link (`https://github.com/razamit/audio_transcriber`).

Privacy gate at posted, item by item: no client named or identifiable; nothing drawn from `docs/emails/` or `docs/calls/`; no credentials, tokens, IDs, hostnames or local user paths, and no assets; commits covering Windows support and the Claude Code plugin (`98dd20d`, `c721666`, `d4fc858`) are pushed to `origin/main`; no personal data of users or testers; every claim and figure traces to `docs/PROGRESS.md` (28 min 10 s Hebrew call on RTX 4090 finished in 118.5 s cached with speaker labels, under 2 minutes; Linux support is explicitly noted as not yet run on a real machine; Claude Code plugin `/transcribe`, local-by-default transcript handling, and local speaker-naming window match `docs/DECISIONS.md` rows 4 to 6).
