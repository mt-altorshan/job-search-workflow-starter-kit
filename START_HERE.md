# Shareable AI job search starter kit

[English](#english) · [Deutsch](#deutsch) · [العربية](#العربية)

## English

This is a reusable, human-in-the-loop AI job-search workflow. The agent helps assess your evidence, find jobs, prepare selected applications and maintain your own tracker. You decide which jobs to pursue and submit applications yourself.

## The easiest way to start

1. Download the ZIP using the link in `README.md` or GitHub's **Code → Download ZIP**, or use the ZIP shared with you. Extract it and open this `START_HERE.md` file. The extracted folder name may vary.
2. Give your AI agent `SKILL.md`, your own CV, and any relevant certificates or references. The single `SKILL.md` file is sufficient to begin; it does not require a particular AI product.
3. Copy the launch prompt below and paste it into your conversation with the agent.
4. Keep your personal documents, populated tracker and generated applications in a separate private folder, outside this repository.

Answer the agent's initial questions. It should assess your evidence and preferences before recommending jobs. Choose from its shortlist before it creates application documents. If your agent cannot access local files, upload the documents and ask for downloadable outputs.

**Copy this prompt:**

> Read the attached SKILL.md and use it to run my own job search. First read my CV and the evidence I provide. If I already have a tracker or application folders, inspect and preserve them; otherwise create a fresh tracker and an organised workspace. Tell me which tools you can actually use. Assess my strengths and gaps, then ask me focused questions in small batches about my skills, examples, locations, salary, work model, availability and exclusions. Challenge weak assumptions without inventing experience. Once we have the essential answers, show me a verified shortlist ranked by evidenced suitability and explain any eligibility questions. Do not create applications until I select jobs. After selection, recheck the adverts and produce carefully tailored, visually checked documents. I will submit them and tell you what I sent; then reconcile the submissions, update the tracker once, archive finished folders and prepare unsent follow-ups if I opt in. Never send emails, submit applications, sign documents or accept an offer for me without explicit authorisation. Save enough state that I can resume with you or another agent.

## Optional local setup

If your agent can run Python3.10 or later:

```text
python scripts/workspace.py init --root "/path/to/my-job-search"
python scripts/workspace.py validate --root "/path/to/my-job-search"
python scripts/workspace.py summary --root "/path/to/my-job-search"
```

Windows example: replace the root with a folder such as `C:\Users\YourName\Documents\MyJobSearch`. These commands are examples, not a requirement to use that operating system. Initialisation creates an empty JSON tracker and preferences file; it does not search or apply on its own.

## How to continue

- **Find jobs:** “Find up to ten suitable new jobs under my saved preferences. Check current employer adverts and my history; don't pad the list.”
- **Prepare selected jobs:** “Prepare roles 2, 4 and 7. Keep unresolved eligibility questions separate. Follow my CV reference and certificate order.”
- **Record submissions:** “I submitted 2 and 4 today; 7 failed at the portal. For 2 I entered [salary/location]. Update the tracker, preserve submitted versions and archive only completed work.”
- **Review the week:** “Review replies and deadlines, then compare application cohorts of similar ages. What produced suitable interviews? What should change?”
- **Switch agents:** “Read SKILL.md, my verified profile/preferences, tracker, recent events and session notes. Tell me the current state and continue the next authorised task.”

## What tools affect

A text-only agent can assess uploaded material, ask questions, draft documents and maintain a text/JSON tracker. Live vacancy verification requires browsing; polished PDFs require file/rendering tools; email/calendar operations require your connected account and appropriate authorisation. Uploading this kit does not connect any of those services or create background automations.

For Codex installation on Windows, Linux or macOS, follow [docs/INSTALLATION.md](docs/INSTALLATION.md). Other agents can simply read `SKILL.md`; account access and file capabilities are not bundled.

The helper now enforces schema1.1. Keep candidate work outside this public repository. For existing trackers preserve the original and deliberately map its fields; the helper does not silently migrate incomplete bootstrap data. See [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md) for safe updates and recovery.

This kit contains no personal CV, certificates, email addresses, application history, salary figures or location preferences belonging to its original creator. Keep your populated workspace private. Review what you share with any AI service.

## Deutsch

Dieses Starterpaket hilft dir, mit einem KI-Assistenten deine eigene Stellensuche zu organisieren. Der Assistent bewertet deine belegten Kenntnisse, sucht passende Stellen, erstellt Unterlagen für ausgewählte Bewerbungen und pflegt deinen Bewerbungstracker. Du entscheidest, welche Stellen du verfolgen möchtest, und reichst die Bewerbungen selbst ein.

### In vier Schritten starten

1. Lade das ZIP über den Link in `README.md` oder über **Code → Download ZIP** auf GitHub herunter, oder verwende ein geteiltes ZIP. Entpacke es und öffne `START_HERE.md`; der Ordnername kann variieren.
2. Gib deinem KI-Assistenten `SKILL.md`, deinen eigenen Lebenslauf und relevante Zeugnisse oder Referenzen. Zum Einstieg reicht ein Assistent, der diese Datei lesen kann; eine spezielle Skill-Funktion ist nicht erforderlich.
3. Kopiere den folgenden Startprompt in das Gespräch mit deinem Assistenten.
4. Bewahre persönliche Dokumente, den ausgefüllten Tracker und erstellte Bewerbungsunterlagen in einem separaten privaten Ordner außerhalb dieses Repositorys auf.

**Diesen Startprompt kopieren:**

> Lies die beigefügte Datei SKILL.md und nutze sie, um meine eigene Stellensuche zu begleiten. Führe unser Gespräch auf Deutsch; stimme die Sprache der Bewerbungsunterlagen auf die jeweilige Stellenanzeige ab. Lies zunächst meinen Lebenslauf und die Nachweise, die ich bereitstelle. Falls ich bereits einen Bewerbungstracker oder Bewerbungsordner habe, prüfe und bewahre sie; andernfalls lege einen neuen Tracker und einen übersichtlichen Arbeitsordner an. Sage mir, welche Werkzeuge du tatsächlich nutzen kannst. Bewerte meine Stärken und Lücken und stelle mir anschließend gezielte Fragen in kleinen Gruppen zu meinen Fähigkeiten, Praxisbeispielen, Wunschorten, Gehaltsvorstellungen, Arbeitsmodell, Verfügbarkeit und Ausschlüssen. Hinterfrage schwache Annahmen, ohne Erfahrungen zu erfinden. Sobald die wesentlichen Fragen geklärt sind, zeige mir eine überprüfte, nach belegter Eignung priorisierte Stellenliste und benenne offene Fragen zu den Voraussetzungen. Erstelle keine Bewerbungsunterlagen, bevor ich Stellen ausgewählt habe. Prüfe nach meiner Auswahl die Anzeigen erneut und erstelle sorgfältig angepasste, visuell geprüfte Unterlagen. Ich reiche die Bewerbungen selbst ein und teile dir mit, was ich tatsächlich verschickt habe. Gleiche anschließend die Einreichungen mit den vorhandenen Belegen ab, aktualisiere den Tracker ohne Doppelzählungen, archiviere abgeschlossene Vorgänge und bereite ungesendete Nachfass-E-Mails vor, wenn ich das wünsche. Versende ohne meine ausdrückliche Erlaubnis keine E-Mails, reiche keine Bewerbungen ein, unterschreibe keine Dokumente und nimm keine Angebote an. Speichere genügend Informationen, damit ich mit dir oder einem anderen Assistenten weiterarbeiten kann.

Beantworte die Rückfragen des Assistenten. Er soll dein Profil und deine Wünsche verstehen, bevor er Stellen empfiehlt. Wähle aus der Liste aus, bevor er Unterlagen erstellt. Falls er keine lokalen Dateien öffnen kann, lade die benötigten Dokumente hoch und bitte um herunterladbare Ergebnisse.

### So geht es weiter

- **Stellen suchen:** „Finde bis zu zehn passende neue Stellen nach meinen gespeicherten Wünschen. Prüfe aktuelle Arbeitgeberanzeigen und meine bisherigen Bewerbungen. Fülle die Liste nicht mit ungeeigneten Stellen auf.“
- **Unterlagen erstellen:** „Bereite die Stellen 2, 4 und 7 vor. Halte offene Eignungsfragen getrennt. Beachte meine Lebenslaufvorlage und die vereinbarte Reihenfolge der Nachweise.“
- **Einreichungen erfassen:** „Ich habe heute 2 und 4 eingereicht; bei 7 ist das Portal gescheitert. Bei 2 habe ich [Gehalt/Standort] angegeben. Aktualisiere den Tracker, bewahre die eingereichten Versionen und archiviere nur abgeschlossene Vorgänge.“
- **Woche auswerten:** „Prüfe Antworten und Fristen und vergleiche Bewerbungen mit ähnlichem Einreichungsalter. Was führte zu passenden Vorstellungsgesprächen? Was sollten wir ändern?“
- **Assistenten wechseln:** „Lies SKILL.md, mein geprüftes Profil, meine Präferenzen, den Tracker und die letzten Ereignisse und Notizen. Beschreibe den aktuellen Stand und setze die nächste bereits erlaubte Aufgabe fort.“

### Werkzeuge und Datenschutz

Ein textbasierter Assistent kann bereitgestellte Unterlagen bewerten und Texte entwerfen. Aktuelle Stellenprüfung benötigt Webzugriff; geprüfte PDFs benötigen Erstellungs- und Darstellungswerkzeuge. E-Mail- und Kalenderfunktionen setzen deine verbundenen Konten und deine Erlaubnis voraus. Das Starterpaket verbindet keine Konten und richtet keine Hintergrundautomatisierung ein. Falls ein Werkzeug fehlt, muss der Assistent das klar benennen.

Die optionale lokale Einrichtung steht in [docs/INSTALLATION.md](docs/INSTALLATION.md); die dortigen Python-Befehle funktionieren unabhängig von der Gesprächssprache. Für den Tracker gelten die Regeln in [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md). Bewahre bestehende Tracker und Originaldateien. Teile nur das saubere Starterpaket und prüfe, welche persönlichen Informationen du einem KI-Dienst bereitstellst.

## العربية

تساعدك هذه الحزمة على تنظيم بحثك عن عمل بالتعاون مع مساعد ذكاء اصطناعي. يراجع المساعد مؤهلاتك المثبتة، ويبحث عن وظائف مناسبة، ويجهز مستندات الوظائف التي تختارها، ويحافظ على سجل طلباتك. أنت تختار الوظائف وترسل الطلبات بنفسك.

### ابدأ بأربع خطوات

1. نزّل ملف ZIP من رابط `README.md` أو عبر **Code → Download ZIP** على GitHub، أو استخدم الملف المرسل إليك. فك الضغط وافتح `START_HERE.md`؛ قد يختلف اسم المجلد الناتج.
2. أعطِ مساعدك ملف `SKILL.md` وسيرتك الذاتية والشهادات أو خطابات التوصية ذات الصلة. يكفي أن يتمكن المساعد من قراءة الملف؛ لا تحتاج إلى ميزة خاصة لتثبيت المهارات.
3. انسخ نص البدء أدناه والصقه في محادثتك مع المساعد.
4. احتفظ بوثائقك الشخصية وسجل طلباتك المعبأ ببياناتك وملفات التقديم في مجلد خاص منفصل، خارج مستودع المشروع.

**انسخ نص البدء التالي:**

> اقرأ ملف SKILL.md المرفق واستخدمه لمساعدتي في إدارة بحثي عن عمل. تواصل معي باللغة العربية، واكتب مستندات التقديم باللغة المناسبة لكل إعلان وظيفي. اقرأ أولًا سيرتي الذاتية والوثائق التي أقدمها. إذا كان لدي سجل طلبات أو مجلدات تقديم موجودة، فراجعها وحافظ عليها؛ وإلا فأنشئ سجلًا جديدًا ومجلد عمل منظمًا. أخبرني بالأدوات التي تستطيع استخدامها فعلًا. قيّم نقاط قوتي والجوانب التي تحتاج إلى تطوير، ثم اسألني أسئلة محددة على دفعات صغيرة عن مهاراتي وأمثلة خبرتي والمدن المفضلة وتوقعات الراتب ونظام العمل وموعد التفرغ والوظائف التي أستبعدها. ناقش الافتراضات الضعيفة دون اختلاق خبرة أو مؤهلات. بعد توضيح المعلومات الأساسية، اعرض قائمة وظائف جرى التحقق منها، مرتبة حسب مدى ملاءمتها المثبتة، وبيّن أي أسئلة لم تُحسم بشأن استيفاء الشروط. لا تنشئ مستندات التقديم قبل أن أختار الوظائف. بعد اختياري، أعد التحقق من الإعلانات وجهّز مستندات مخصصة بعناية ومراجعة بصريًا. سأرسل الطلبات بنفسي وأخبرك بما أرسلته بالفعل. بعد ذلك طابق الطلبات مع أدلة الإرسال المتاحة، وحدّث السجل دون احتساب الطلب نفسه مرتين، وأرشف الملفات المكتملة، وجهّز مسودات متابعة غير مرسلة إذا رغبت في ذلك. لا ترسل بريدًا إلكترونيًا ولا تقدم طلبًا ولا توقّع مستندًا ولا تقبل عرضًا نيابة عني دون إذن صريح مني. احفظ معلومات كافية لكي أتمكن من متابعة العمل معك أو مع مساعد آخر.

أجب عن أسئلة المساعد حتى يفهم خبرتك وتفضيلاتك قبل ترشيح الوظائف. اختر الوظائف أولًا، ثم اطلب إعداد مستنداتها. إذا تعذر عليه الوصول إلى ملفاتك المحلية، فارفع المستندات اللازمة واطلب نتائج قابلة للتنزيل.

### كيف تتابع العمل

- **البحث عن وظائف:** «ابحث عن عشر وظائف جديدة مناسبة كحد أقصى وفق تفضيلاتي المحفوظة. تحقق من إعلانات أصحاب العمل الحالية وسجل طلباتي. لا تضف وظائف ضعيفة الملاءمة لمجرد إكمال العدد.»
- **إعداد المستندات:** «جهّز مستندات الوظائف 2 و4 و7. افصل الحالات التي لا تزال شروطها بحاجة إلى توضيح. اتبع نموذج سيرتي الذاتية وترتيب الشهادات المتفق عليه.»
- **تسجيل الطلبات:** «قدمت اليوم للوظيفتين 2 و4؛ أما 7 فلم يكتمل تقديمها بسبب مشكلة في البوابة. أدخلت للوظيفة 2 [الراتب/الموقع]. حدّث السجل، واحفظ النسخ التي أرسلتها، وأرشف الحالات المكتملة فقط.»
- **مراجعة الأسبوع:** «راجع الردود والمواعيد النهائية، وقارن طلبات مضى على تقديمها وقت متقارب. ما الذي أدى إلى مقابلات مناسبة؟ وما الذي ينبغي تغييره؟»
- **الانتقال إلى مساعد آخر:** «اقرأ SKILL.md وملفي الشخصي الموثق وتفضيلاتي وسجل الطلبات وآخر الأحداث والملاحظات. وضّح الوضع الحالي وتابع المهمة التالية المصرح بها بالفعل.»

### الأدوات والخصوصية

يستطيع المساعد النصي تقييم المستندات التي تقدمها وصياغة النصوص. التحقق من الوظائف الحالية يتطلب تصفح الويب، وإنتاج ملفات PDF ومراجعة شكلها يتطلب الأدوات المناسبة. استخدام البريد والتقويم يعتمد على ربط حساباتك ومنح الصلاحيات اللازمة. رفع هذه الحزمة لا يربط حساباتك ولا ينشئ مهام تعمل تلقائيًا في الخلفية. يجب أن يوضح المساعد أي أدوات غير متاحة له.

تجد الإعداد المحلي الاختياري في [docs/INSTALLATION.md](docs/INSTALLATION.md)، وتعمل أوامر Python الواردة فيه بغض النظر عن لغة المحادثة. قواعد السجل موجودة في [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md). حافظ على السجلات والوثائق الأصلية الموجودة. شارك حزمة البداية النظيفة فقط، وراجع المعلومات الشخصية التي تقدمها لأي خدمة ذكاء اصطناعي.
