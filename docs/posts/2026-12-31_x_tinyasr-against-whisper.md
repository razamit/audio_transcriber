# Posted: X, TinyASR against Whisper (2026-12-31)

Platform: X. Posted 2026-12-31, 16:24, by Amit, as a quote of Pavel Durov's post of 2026-12-29. https://x.com/razamit/status/2138642465758253133
Source: docs/PROGRESS.md entry 2026-12-31; docs/DECISIONS.md row 8; docs/tickets/tinyasr-as-another-engine.md.
Variants: none. Assets: assets/2026-12-31_tinyasr-against-whisper_1.png.
Privacy gate: passed 2026-12-31 (posted).

---

פאבל טוען שהמודל TinyASR של טלגרם הוא המודל המקומי הכי טוב ב 75 שפות. אז שלחתי את קלוד לבדוק האם הוא יכול להחליף א המודלים שאני משתמש בהם בכלי התמלול המקומי בקוד פתוח שלי (audio_transcriber) על Whisper.
הרצנו את שניהם על Mac Mini עם Apple M5 Pro ו 64 GB, על אותו אודיו פומבי בלבד ועם אותו ניקוי טקסט: בערך 8.3 שעות (2.8 עברית, 5.5 אנגלית) ב 3,543 קטעים וקבצים.
אצלי Whisper רץ על ה GPU דרך MLX:
- בעברית large-v3 של ivrit.ai (בערך 3 GB)
- באנגלית large-v3-turbo (בערך 1.6 GB).
מולו הבילד המקומי של TinyASR (רישיון Apache 2.0, ברירת מחדל, 4 threads), חבילת שפה של 32 עד 38 MB.
התוצאות: מבחינת דיוק, Whisper ניצח בכל סט. המספרים הם מילים שגויות מתוך 100 (נמוך עדיף, Whisper מול TinyASR). הטבלה המלאה בתמונה, כמה דוגמאות:
- משפטים מוקראים בעברית (500 הקטעים הנקיים של FLEURS): 10.1% מול 13.9%
- קטעים מתאגיד כאן בעברית: 8.0% מול 12.0%
- ראיון 5 דקות בעברית (ivrit.ai): 1.5% מול 2.0%
- שיחות משקיעים פומביות באנגלית (Earnings-22): 19.1% מול 23.2%
- פגישות עם מיקרופון רחוק (AMI): 42.0% מול 45.1% (שניהם גרועים, לפחות בזה יש הסכמה)
איפה TinyASR כן מרשים? קטן בערך פי 80 בעברית, ולוקח בשיא 0.4 GB זיכרון מול 5.6 GB. בראיון העברי (4 ריצות) סיים בערך ב 4 שניות מול 33, בערך פי 8 יותר מהר.
ב 110 דקות של שיחות המשקיעים הם כמעט שווים: 70 שניות מול 85. בנוסף הוא נותן חותמת זמן לכל מילה.
היה גם מקום אחד ש Whisper נפל בו: חיברנו 365 משפטים בעברית לשעה מלאכותית אחת, Whisper כתב רק בערך 70% מהמילים ו TinyASR בערך 95%.
מה מפריע במעבר: אין חבילה מוכנה למק, ווינדוס או לינוקס וצריך לקמפל לבד, ואין לו שורות קצרות שהכלי שלי צריך להפרדת דוברים. מה לא נבדק: ווינדוס, לינוקס, מחשב בלי כרטיס מסך (שם מודל קטן אמור הכי לעזור), טלפונים, הפרדת דוברים איתו ושיחות טלפון בעברית (לא מצאנו סט פומבי חינמי).
בינתיים ה 3 GB שלי נשארים במקומם :) אבל ב 36MB זה בהחלט מרשים.

[image: assets/2026-12-31_tinyasr-against-whisper_1.png]

---

Text read from the public post page; blank lines, if any, are not kept by that reading.

Privacy gate at posted, item by item: no client named or identifiable; nothing drawn from `docs/emails/` or `docs/calls/`; no credentials, hostnames or user paths in the text or the picture; nothing unannounced; no personal data; every number is in the 2026-12-31 progress entry, rounded. The one figure Amit added, 36 MB, is the Hebrew pack in the unit TinyASR's own card uses (36.0 MiB; 37.8 MB on disk). All audio behind the numbers is public.

## Reply about Zipformer2

Text Amit chose on 2026-12-31 as his reply to the person who brought up Zipformer2. He posts it himself. Not confirmed as posted here, and no link yet. Source: the 2026-12-31 progress entry on Zipformer2 and decision row 10. Privacy gate on the draft: passed, public test sets only, nobody named.

הרצתי את Zipformer2 על אותם סטים בעברית. 15.8% מילים שגויות מול 10.1% של Whisper במשפטים מוקראים ו 11.6% מול 8.0% בקטעים של כאן. מצד שני הוא סיים ראיון של 5 דקות ב 3 שניות עם 0.4 GB זיכרון במקום 5.6
