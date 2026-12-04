# Job Search Workflow Starter Kit

[**Download ZIP · ZIP herunterladen · تنزيل ZIP**](https://github.com/mt-altorshan/job-search-workflow-starter-kit/archive/refs/heads/main.zip)

[English](#english) · [Deutsch](#deutsch) · [العربية](#العربية)

## English

A portable, human-in-the-loop workflow for a candidate and their AI agent. Read a CV, ask focused questions, screen real jobs against evidence, prepare selected applications, and keep a trustworthy tracker.

**Release candidate: `1.0.0-rc.6`. Nothing is submitted, sent or published automatically.** This is a playbook plus a small local tracker helper, not a hosted service or an autonomous application bot. No paid API, Python library, account connector or native skill support is required to read the workflow.

## Start in five minutes

For four simple setup steps in **English, Deutsch or العربية**, read [QUICK_START.txt](QUICK_START.txt). You can also send that file alongside the ZIP. [START_HERE.md](START_HERE.md) includes a launch prompt and continuation examples in all three languages.

1. Click **Download ZIP** above, or **Code → Download ZIP** on GitHub. Extract the download and open [START_HERE.md](START_HERE.md) inside the extracted folder. Its name may vary depending on how you downloaded it.
2. Give your agent [SKILL.md](SKILL.md) and your own CV in a **separate private workspace**.
3. Let it assess the evidence and ask questions before searching. Choose jobs before it prepares documents. Submit applications yourself, then tell it what you actually sent.

The single `SKILL.md` remains usable by an agent without native skills. The full folder adds templates, tracker tools and documentation. Optional live browsing, email and calendar access depend on your agent's capabilities and your permission.

## Optional tracker helper

Python 3.10+; standard library only. From this repository, choose a workspace **outside the repository**:

```text
python scripts/workspace.py init --root /path/to/private-job-search
python scripts/workspace.py validate --root /path/to/private-job-search
python scripts/workspace.py summary --root /path/to/private-job-search
```

On Windows use `py -3` and a path such as `"$HOME\Documents\MyJobSearchPrivate"`; on Linux/macOS use `python3` and `"$HOME/MyJobSearchPrivate"`. The helper refuses to initialise candidate data inside this public kit. It preserves candidate files and creates or appends deny-by-default workspace `.gitignore` rules while retaining existing rules. Already tracked files need separate Git review; ignore rules do not untrack them. It never accesses email or the network.

For updates, prepare a complete schema-valid replacement JSON in the private workspace. Read the current SHA256 using `validate`, then:

```text
python scripts/workspace.py update --root /path/to/private-job-search --input /path/to/private-job-search/replacement.json --expected-sha256 CURRENT_SHA256
```

An update validates first, locks cooperating writers, checks the expected digest, writes a byte-exact backup, and atomically replaces the tracker. Stale input or a failed backup aborts. The separate `restore` command recovers a corrupt or missing current tracker from a validated backup while preserving existing damaged bytes. See [schema and recovery](docs/TRACKER_SCHEMA.md), including the stricter rc.2 reconciliation checks. Legacy bootstrap schema1.0 is not silently migrated.

## What stays under human control

- Which roles to pursue and which factual/personal claims to use.
- Application submission, messages, invitations, signatures and offer decisions.
- Account access, calendar writes, file deletion and publishing.

Receipts are not interview invitations; prepared files and failed portals are not applications. Equivalent vacancies share one unique-job identity. Further submissions need an explicit `repeat_of` link and explanation, so importing the same application under a new ID does not silently increase the count. Accepted offers and completed interviews need their own evidenced milestone events; a submission confirmation cannot establish either. Salary estimates and missing evidence remain labelled.

## Repository contents

```text
SKILL.md                 compact agent instructions, usable alone
START_HERE.md            copy-and-paste launch prompt
scripts/workspace.py     validation, summaries, atomic updates and backups
scripts/release.py       public-file audit, checksums and release archive
templates/               generic CV, letter and email templates
tests/                   unit tests and an offline fictional-candidate journey
tests/fixtures/          explicitly synthetic input only
docs/                    installation, schema, workflow and security details
.github/workflows/       CI checks; no publication job
```

## Privacy by default

The repository `.gitignore` ignores **everything except named public files**. Candidate CVs, certificates, generated applications, populated trackers, email exports, tokens and browser profiles are not on that list. Release packaging uses the same explicit public-file list and refuses symlinks. A release audit also checks tracked paths and likely secret/private-content patterns in both public working files and staged versions.

This is defence against accidents, not a guarantee against deliberate `git add -f`, sensitive text pasted into an allowed source file, malicious tools or a compromised account. Review the staged diff and archive before any public release. Never commit candidate data even in bug reports. See [SECURITY.md](SECURITY.md).

## Development and release checks

```text
python -I -m unittest discover -s tests -v
python scripts/release.py audit
python scripts/release.py build --output /path/outside/repository/releases
python scripts/release.py verify
```

The clean-room runner copies only public source files into a temporary directory, uses a fictional candidate, blocks network/subprocess access in its scenario process, and rejects reads outside the clean test/runtime roots:

```text
python scripts/clean_room.py
```

It exercises intake evidence, research, selection, review drafts, simulated user-confirmed submission, reconciliation, equivalence, interview/offer/closure events, follow-up suppression and backups. It does **not** prove that an LLM reasons correctly, that live jobs are open, that credentials work or that PDF layout is correct. Those require a separately authorised live pilot.

CI tests Windows, Ubuntu and macOS on Python3.10 and3.12. [Run #3](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/46300856157) passed all six jobs on the previous rc.5 commit. [Run #4](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47232930071) passed Windows and Ubuntu, but both macOS jobs were cancelled before any steps ran because hosted runners were unavailable. These runs do not validate the rc.6 changes. See [RELEASE_REPORT.md](RELEASE_REPORT.md) for evidence and the [offline agent pilot](docs/PILOT_REPORT.md) for its scope and limits.

## Installation and configuration

[Cross-platform Codex setup and optional capabilities](docs/INSTALLATION.md). Do not copy your credentials, browser profile or personal `config.toml` into this repository. This project is independent and is not an OpenAI product.

## Contributing and licence

[CONTRIBUTING.md](CONTRIBUTING.md) describes synthetic-only tests and the release checklist. Code, templates and instructions are licensed under [MIT](LICENSE). Candidate documents remain their owners' data and are not covered or redistributed by this repository's licence.

## Deutsch

Ein übertragbarer Arbeitsablauf für deine Stellensuche mit einem KI-Assistenten: Lebenslauf auswerten, gezielte Fragen beantworten, echte Stellen anhand belegter Kenntnisse prüfen, ausgewählte Bewerbungen vorbereiten und einen verlässlichen Bewerbungstracker führen.

**Release Candidate: `1.0.0-rc.6`. Bewerbungen, Nachrichten und Veröffentlichungen erfolgen nicht automatisch.** Das Paket besteht aus einer Anleitung und einem kleinen lokalen Tracker-Helfer. Es ist kein gehosteter Dienst und kein autonomer Bewerbungsbot. Zum Lesen der Anleitung brauchst du weder eine kostenpflichtige API noch Python-Bibliotheken, verbundene Konten oder eine spezielle Skill-Funktion.

### In fünf Minuten starten

1. Klicke oben auf **ZIP herunterladen** oder auf GitHub auf **Code → Download ZIP**. Entpacke die Datei und öffne [START_HERE.md](START_HERE.md) im entpackten Ordner. Dessen Name kann je nach Download variieren.
2. Gib deinem Assistenten [SKILL.md](SKILL.md), deinen eigenen Lebenslauf und relevante Zeugnisse. Bewahre persönliche Dateien in einem **separaten privaten Arbeitsordner** auf.
3. Kopiere den deutschen Startprompt aus `START_HERE.md`. Beantworte die Fragen des Assistenten und wähle Stellen aus, bevor er Bewerbungsunterlagen erstellt. Reiche die Bewerbungen selbst ein und teile ihm anschließend mit, was du tatsächlich verschickt hast.

[QUICK_START.txt](QUICK_START.txt) enthält eine kurze Anleitung auf Englisch, Deutsch und Arabisch und kann zusammen mit dem ZIP geteilt werden. `START_HERE.md` bietet Startprompts und Beispiele für die weitere Zusammenarbeit in allen drei Sprachen. Auch ohne native Skill-Unterstützung kann ein Assistent `SKILL.md` einfach lesen.

### Optionaler Tracker

Der Helfer benötigt Python 3.10 oder neuer und nur die Standardbibliothek. Führe die folgenden Befehle im Repository aus und wähle für deine persönlichen Daten einen Ordner **außerhalb des Repositorys**:

```text
python scripts/workspace.py init --root /path/to/private-job-search
python scripts/workspace.py validate --root /path/to/private-job-search
python scripts/workspace.py summary --root /path/to/private-job-search
```

Unter Windows verwende `py -3`, unter Linux/macOS `python3`. Ersetze den Beispielpfad durch deinen privaten Ordner. Der Helfer bewahrt Kandidatendateien und erstellt oder ergänzt Git-Ausschlussregeln. Bereits von Git erfasste Dateien werden dadurch nicht nachträglich entfernt. Er greift weder auf E-Mails noch auf das Netzwerk zu.

Für Änderungen bereitest du eine vollständige, gültige Ersatzdatei vor und ermittelst mit `validate` den aktuellen SHA256-Wert:

```text
python scripts/workspace.py update --root /path/to/private-job-search --input /path/to/private-job-search/replacement.json --expected-sha256 CURRENT_SHA256
```

Updates prüfen die Daten, sperren kooperierende Schreibzugriffe, kontrollieren den Hash, sichern die bisherigen Bytes und ersetzen den Tracker atomar. Veraltete Eingaben oder fehlgeschlagene Sicherungen brechen den Vorgang ab. Mit `restore` lässt sich ein beschädigter oder fehlender Tracker aus einer geprüften Sicherung wiederherstellen. Einzelheiten und Regeln für ältere Daten stehen in [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md), derzeit auf Englisch.

### Deine Entscheidungen bleiben bei dir

- Du wählst Stellen und entscheidest, welche persönlichen Angaben und belegten Aussagen verwendet werden.
- Du kontrollierst Einreichungen, Nachrichten, Einladungen, Unterschriften und Angebotsentscheidungen.
- Kontozugriff, Kalenderänderungen, Dateilöschungen und Veröffentlichungen benötigen deine Erlaubnis.

Eine Eingangsbestätigung ist keine Einladung; vorbereitete Dateien und fehlgeschlagene Portale sind keine Einreichungen. Gleichwertige Anzeigen gehören zu einer gemeinsamen Stellenidentität. Echte weitere Einreichungen benötigen `repeat_of` und eine Erklärung. Angenommene Angebote und absolvierte Interviews erfordern eigene belegte Ereignisse. Schätzungen und fehlende Nachweise bleiben gekennzeichnet.

### Dateien, Datenschutz und Werkzeuge

`SKILL.md` enthält die Arbeitsanleitung, `START_HERE.md` den Einstieg, `templates/` allgemeine Vorlagen und `scripts/workspace.py` den optionalen Tracker-Helfer. `tests/` enthält ausschließlich synthetische Tests; `docs/` erläutert Einrichtung, Ablauf und Schema. Die technischen Referenzen sind derzeit auf Englisch.

Das öffentliche Repository erlaubt standardmäßig nur ausdrücklich benannte Projektdateien. Lebensläufe, Zeugnisse, ausgefüllte Tracker, erstellte Bewerbungen, E-Mail-Exporte, Zugangsdaten und Browserprofile gehören nicht hinein. Der Paketbau nutzt dieselbe Dateiliste und lehnt symbolische Verknüpfungen ab. Die Prüfung untersucht auch vorgemerkte Git-Versionen auf typische sensible Inhalte. Das ersetzt keine menschliche Durchsicht: Erzwungenes Hinzufügen, private Angaben in erlaubten Dateien oder alte Git-Historie können den Schutz umgehen. Siehe [SECURITY.md](SECURITY.md).

Aktuelle Stellenprüfung benötigt Webzugriff; PDF-Erstellung und visuelle Prüfung benötigen passende Werkzeuge. E-Mail und Kalender setzen verbundene Konten und deine Erlaubnis voraus. Das Paket verbindet keine Konten automatisch. Die [Einrichtungsanleitung](docs/INSTALLATION.md) beschreibt optionale Fähigkeiten für Codex und andere Agenten. Kopiere keine Zugangsdaten oder persönlichen Konfigurationsdateien ins Repository. Dieses Projekt ist unabhängig und kein OpenAI-Produkt.

### Tests und Lizenz

Entwicklungsprüfungen:

```text
python -I -m unittest discover -s tests -v
python scripts/clean_room.py
python scripts/release.py audit
python scripts/release.py build --output /path/outside/repository/releases
python scripts/release.py verify
```

Der Clean-Room-Test simuliert den Ablauf mit einer erfundenen Person und ohne echte Konten. Er beweist weder die Qualität der KI-Entscheidungen noch aktuelle Stellenverfügbarkeit, funktionierende Integrationen oder korrektes PDF-Layout. Die CI-Konfiguration sieht Windows, Ubuntu und macOS vor; die tatsächlichen lokalen Ergebnisse und Grenzen stehen in [RELEASE_REPORT.md](RELEASE_REPORT.md). Die bloße Konfiguration belegt keine erfolgreichen Remote-Läufe.

Code, Vorlagen und Anleitung stehen unter [MIT](LICENSE). Persönliche Bewerbungsunterlagen bleiben Daten ihrer Eigentümer und werden nicht mit diesem Repository weitergegeben. Beiträge und Fehlerberichte dürfen nur erfundene Beispieldaten enthalten; siehe [CONTRIBUTING.md](CONTRIBUTING.md).

## العربية

سير عمل يمكنك استخدامه مع مساعد ذكاء اصطناعي لإدارة بحثك عن عمل: قراءة سيرتك الذاتية، وطرح أسئلة محددة، والتحقق من وظائف حقيقية بناءً على مؤهلاتك المثبتة، وتجهيز الطلبات التي تختارها، والحفاظ على سجل موثوق.

**نسخة مرشحة للإصدار: `1.0.0-rc.6`. لا تُرسل الطلبات أو الرسائل ولا تُنشر الملفات تلقائيًا.** هذه الحزمة دليل عمل مع أداة محلية صغيرة لسجل الطلبات، وليست خدمة مستضافة أو روبوتًا يقدم للوظائف تلقائيًا. قراءة الدليل لا تتطلب واجهة برمجة مدفوعة أو مكتبات Python إضافية أو ربط حسابات أو دعمًا خاصًا للمهارات.

### ابدأ خلال خمس دقائق

1. اضغط **تنزيل ZIP** أعلى الصفحة، أو اختر **Code → Download ZIP** من GitHub. فك الضغط وافتح [START_HERE.md](START_HERE.md) داخل المجلد الناتج؛ قد يختلف اسم المجلد بحسب طريقة التنزيل.
2. أعطِ مساعدك ملف [SKILL.md](SKILL.md) وسيرتك الذاتية والشهادات ذات الصلة. احتفظ ببياناتك في **مجلد عمل خاص منفصل**.
3. انسخ نص البدء العربي من `START_HERE.md`. أجب عن أسئلة المساعد واختر الوظائف قبل أن يجهز مستنداتها. أرسل الطلبات بنفسك، ثم أخبره بما أرسلته بالفعل.

يتضمن [QUICK_START.txt](QUICK_START.txt) خطوات مختصرة بالإنجليزية والألمانية والعربية، ويمكن مشاركته بجانب ملف ZIP. يحتوي `START_HERE.md` على نص البدء وأمثلة المتابعة باللغات الثلاث. يستطيع أي مساعد قادر على قراءة الملفات استخدام `SKILL.md` دون تثبيت مهارة خاصة.

### أداة سجل الطلبات الاختيارية

تحتاج الأداة إلى Python 3.10 أو أحدث، وتستخدم المكتبة القياسية فقط. شغّل الأوامر التالية من مجلد المشروع، واختر مجلدًا لبياناتك الشخصية **خارج المستودع**:

```text
python scripts/workspace.py init --root /path/to/private-job-search
python scripts/workspace.py validate --root /path/to/private-job-search
python scripts/workspace.py summary --root /path/to/private-job-search
```

استخدم `py -3` في Windows أو `python3` في Linux وmacOS، واستبدل المسار التوضيحي بمسار مجلدك الخاص. تحافظ الأداة على وثائقك وتنشئ قواعد استبعاد Git أو تضيفها إلى القواعد الموجودة. هذه القواعد لا تزيل الملفات التي سبق تتبعها في Git. لا تصل الأداة إلى بريدك أو إلى الشبكة.

لتحديث السجل، جهّز ملفًا بديلًا كاملًا ومستوفيًا للقواعد، واحصل على قيمة SHA256 الحالية باستخدام `validate`، ثم شغّل:

```text
python scripts/workspace.py update --root /path/to/private-job-search --input /path/to/private-job-search/replacement.json --expected-sha256 CURRENT_SHA256
```

يتحقق التحديث من البيانات ويمنع تعارض عمليات الكتابة المتعاونة ويفحص البصمة ويحفظ نسخة احتياطية قبل الاستبدال الآمن. يُلغى التحديث إذا كانت البيانات قد تغيرت أو تعذر النسخ الاحتياطي. يستطيع الأمر `restore` استعادة سجل تالف أو مفقود من نسخة احتياطية صالحة. التفاصيل وقواعد البيانات الأقدم موجودة في [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md)، باللغة الإنجليزية حاليًا.

### القرارات تظل بيدك

- أنت تختار الوظائف وتقرر المعلومات الشخصية والادعاءات المدعومة بالأدلة التي ستستخدمها.
- أنت تتحكم في إرسال الطلبات والرسائل والدعوات والتوقيعات وقرارات قبول العروض.
- الوصول إلى الحسابات وتعديل التقويم وحذف الملفات والنشر تتطلب إذنك.

تأكيد استلام الطلب ليس دعوة لمقابلة. الملفات المجهزة ومحاولات التقديم الفاشلة لا تُحسب طلبات مرسلة. الإعلانات المتكافئة ترتبط بهوية وظيفة واحدة، وأي تقديم إضافي حقيقي يحتاج إلى رابط `repeat_of` وتوضيح. قبول عرض أو إكمال مقابلة يتطلب حدثًا مستقلًا مدعومًا بالأدلة. تبقى تقديرات الرواتب والمعلومات الناقصة معلّمة بوضوح.

### الملفات والخصوصية والأدوات

يحتوي `SKILL.md` على تعليمات سير العمل، و`START_HERE.md` على طريقة البدء، و`templates/` على قوالب عامة، و`scripts/workspace.py` على أداة السجل الاختيارية. يحتوي `tests/` على بيانات اختبار مصطنعة فقط، ويشرح `docs/` الإعداد وسير العمل وبنية السجل. المراجع التقنية مكتوبة بالإنجليزية حاليًا.

لا يسمح المستودع العام افتراضيًا إلا بملفات المشروع المحددة بالاسم. لا تضع فيه سيرتك أو شهاداتك أو سجل طلباتك المعبأ أو مستندات التقديم الناتجة أو رسائلك المصدرة أو بيانات الدخول أو ملفات جلسة المتصفح. يستخدم بناء الحزمة قائمة الملفات نفسها ويرفض الروابط الرمزية. يفحص التدقيق أيضًا النسخ المجهزة للالتزام في Git بحثًا عن أنماط شائعة للمعلومات الحساسة. هذه الإجراءات لا تستبدل المراجعة البشرية؛ فقد تتجاوزها الإضافة القسرية أو البيانات الشخصية المكتوبة داخل ملف مسموح أو سجل Git قديم. راجع [SECURITY.md](SECURITY.md).

التحقق من الوظائف الحالية يتطلب تصفح الويب، وإنشاء ملفات PDF ومراجعة شكلها يتطلب أدوات مناسبة. البريد والتقويم يعتمدان على حساباتك المتصلة وصلاحياتك. لا تربط الحزمة الحسابات تلقائيًا. يشرح [دليل الإعداد](docs/INSTALLATION.md) الإمكانات الاختيارية لاستخدام Codex أو مساعد آخر. لا تنسخ بيانات الدخول أو إعداداتك الشخصية إلى المستودع. هذا مشروع مستقل وليس منتجًا من OpenAI.

### الاختبارات والترخيص

أوامر التحقق للمطورين:

```text
python -I -m unittest discover -s tests -v
python scripts/clean_room.py
python scripts/release.py audit
python scripts/release.py build --output /path/outside/repository/releases
python scripts/release.py verify
```

يحاكي اختبار البيئة المعزولة سير العمل بمرشح خيالي ودون حسابات حقيقية. لا يثبت جودة قرارات النموذج أو توفر الوظائف حاليًا أو عمل التكاملات أو صحة تنسيق PDF. يتضمن إعداد CI اختبارات على Windows وUbuntu وmacOS؛ تجد النتائج المحلية الفعلية والحدود في [RELEASE_REPORT.md](RELEASE_REPORT.md). وجود هذا الإعداد لا يعني أن الاختبارات البعيدة قد نجحت بالفعل.

الكود والقوالب والتعليمات مرخصة بموجب [MIT](LICENSE). تبقى وثائق المرشحين ملكًا لأصحابها ولا تُوزع مع المشروع. استخدم بيانات خيالية فقط في المساهمات وبلاغات الأخطاء؛ راجع [CONTRIBUTING.md](CONTRIBUTING.md).
