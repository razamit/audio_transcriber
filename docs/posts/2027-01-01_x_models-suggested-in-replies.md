# Posted: X, the models suggested in the replies (2027-01-01)

Platform: X. Posted 2027-01-01, 13:09, by Amit, as a quote of his own post of 2026-12-31. https://x.com/razamit/status/2138955816799481975
Source: docs/PROGRESS.md entries 2026-12-31 on Zipformer2 and on the suggested models; docs/DECISIONS.md rows 10 and 11; docs/tickets/zipformer2-hebrew-not-used.md.
Variants: none. Assets: none (a picture of the table was prepared and not used).
Privacy gate: passed 2027-01-01 (posted).

---

אתמול העליתי בדיקה על תמלול מקומי בעברית, ובתגובות הציעו לי עוד מודלים.
אז שלחתי את קלוד לבדוק את כולם.
שניים מהם רצים מקומית, אז הרצנו אותם על המק מיני שלי, על אותו אודיו פומבי בעברית, מול ה Whisper של http://ivrit.ai (בערך 3 GB):
- המודל Zipformer2 של http://ivrit.ai, בסך הכל 72 MB
- הגרסה v7 שלו, שמישהו המשיך לאמן, 63 MB. רצה גם בדפדפן באתר אדווה (את האתר עצמו לא בדקנו)
מילים שגויות מתוך 100
לפי הסדר: Whisper מול Zipformer2 מול v7:
- משפטים מוקראים: 10.1 מול 15.8 מול 14.7
- קטעים מתאגיד כאן: 8.0 מול 11.6 מול 11.9
- ראיון של 5 דקות: 1.5 מול 1.9 מול 2.2

איפה שווה להתשמש ואפילו שווה מאוד? מהירות וזיכרון.
את הראיון הם סיימו ב 3 שניות וקצת על ה CPU, ו Whisper צריך 33 על ה GPU.
בשיא הם לקחו בערך חצי GB זיכרון מול 5.6.
משהו שחסר לי שם: אין להם שורות קצרות שהכלי שלי צריך להפרדת דוברים, ו v7 מותר רק למחקר לא מסחרי.
שיחות טלפון, ווינדוס ולינוקס לא נבדקו.

אבל ראיון של 5 דקות ב 3 שניות ממודל של 72 MB זה מכובד מאוד.
אם צריך משהו מהיר וקל משקל אז לדעתי אחד המודלים האלו + מעבר של LLM על הטקסט לתיקון טעויות נותן לכם משהו לא רע בכלל.

---

Text as Amit pasted it after posting, without the spaces at line ends; an X search returned the same text, with the site links in another form.

Privacy gate at posted, item by item: nobody who replied is named; no client named or identifiable; nothing drawn from `docs/emails/` or `docs/calls/`; no credentials, hostnames or user paths; nothing unannounced; no personal data. Every number is in the 2026-12-31 progress entries, rounded, and none was changed from the draft. The last line, a pass of an LLM over the text to fix mistakes, is Amit's opinion and was not measured. All audio behind the numbers is public.

In the draft and taken out by Amit before posting: Soniox and the ivrit.ai leaderboard (both read, not measured), and the line that the tool stays with Whisper. Decision row 11 still holds.
