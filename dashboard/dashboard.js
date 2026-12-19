"use strict";

// Each UI string has English, German and Arabic versions. Candidate records
// remain in the language and wording stored in the tracker.
const copy = {
  brand: ["Job search dashboard", "Bewerbungsübersicht", "لوحة متابعة البحث عن عمل"],
  language: ["Language", "Sprache", "اللغة"],
  sections: ["Dashboard sections", "Bereiche der Übersicht", "أقسام لوحة المتابعة"],
  loading: ["Connecting…", "Verbindung wird hergestellt…", "جارٍ الاتصال…"],
  live: ["Live · auto-updating", "Live · automatische Aktualisierung", "مباشر · تحديث تلقائي"],
  offline: ["Connection interrupted · showing last saved view", "Verbindung unterbrochen · letzter geladener Stand", "الاتصال منقطع · عرض آخر بيانات محمّلة"],
  unavailable: ["Waiting for the local tracker", "Lokale Bewerbungsliste nicht verfügbar", "بانتظار سجل الطلبات المحلي"],
  refresh: ["Refresh", "Aktualisieren", "تحديث"],
  print: ["Print / PDF", "Drucken / PDF", "طباعة / PDF"],
  overview: ["Overview", "Übersicht", "نظرة عامة"],
  analytics: ["Analytics", "Auswertung", "التحليلات"],
  privateTracker: ["Private application tracker", "Private Bewerbungsliste", "سجل الطلبات الخاص"],
  title: ["Your job search at a glance", "Deine Stellensuche auf einen Blick", "رحلة البحث عن عمل في لمحة"],
  subtitle: ["Keep track of applications, employer replies and upcoming tasks.", "Behalte Bewerbungen, Arbeitgeberantworten und anstehende Aufgaben im Blick.", "تابع طلبات التوظيف وردود جهات العمل والمهام القادمة."],
  confirmedApplications: ["Confirmed applications", "Bestätigte Bewerbungen", "طلبات توظيف مؤكدة"],
  unique: ["{n} distinct vacancies · {r} researched", "{n} verschiedene Stellen · {r} recherchiert", "{n} وظيفة مختلفة · {r} وظيفة جرى البحث عنها"],
  updated: ["Tracker updated {date}", "Bewerbungsliste aktualisiert am {date}", "آخر تحديث للسجل {date}"],
  neverUpdated: ["No tracker updates yet", "Bewerbungsliste noch ohne Aktualisierung", "لم يُحدّث السجل بعد"],
  statistics: ["Application statistics", "Bewerbungsstatistik", "إحصاءات الطلبات"],
  total: ["Total", "Gesamt", "الإجمالي"],
  pending: ["Pending", "Ausstehend", "بانتظار الرد"],
  active: ["In process", "Im Auswahlverfahren", "قيد إجراءات الاختيار"],
  rejected: ["Rejected", "Abgelehnt", "مرفوض"],
  accepted: ["Accepted", "Angenommen", "تم قبول العرض"],
  closed: ["Other closed", "Sonst. abgeschlossen", "مغلقة لأسباب أخرى"],
  share: ["{p} of applications", "{p} der Bewerbungen", "{p} من الطلبات"],
  attention: ["Needs attention", "Handlungsbedarf", "يحتاج إلى اهتمام"],
  nextSevenDays: ["Next 7 days", "Nächste 7 Tage", "الأيام السبعة القادمة"],
  overdue: ["Overdue", "Überfällig", "متأخر"],
  today: ["Today", "Heute", "اليوم"],
  upcoming: ["Coming up", "Demnächst", "قريبًا"],
  undated: ["No date yet", "Noch ohne Termin", "بدون موعد حتى الآن"],
  on_hold: ["On hold", "Zurückgestellt", "معلّق مؤقتًا"],
  noActions: ["No saved actions need attention in this view.", "In dieser Ansicht stehen keine gespeicherten Aufgaben an.", "لا توجد مهام مسجلة تستدعي الاهتمام في هذه القائمة."],
  recent: ["Recent applications", "Neueste Bewerbungen", "أحدث الطلبات"],
  noApplications: ["No confirmed applications yet.", "Noch keine bestätigten Bewerbungen.", "لا توجد طلبات توظيف مؤكدة حتى الآن."],
  distribution: ["Current application status", "Aktueller Bewerbungsstatus", "الحالة الحالية للطلبات"],
  distributionNote: ["Share of confirmed applications by current status.", "Anteil bestätigter Bewerbungen nach aktuellem Status.", "نسبة الطلبات المؤكدة حسب حالتها الحالية."],
  followups: ["Follow-up coverage", "Stand der Nachfragen", "مدى متابعة الطلبات"],
  followupsNote: ["Applications with a confirmed sent follow-up.", "Bewerbungen mit bestätigter versandter Nachfrage.", "الطلبات التي تأكد إرسال متابعة بشأنها."],
  coverage: ["{n} of {total} applications", "{n} von {total} Bewerbungen", "{n} من أصل {total} طلب"],
  sent: ["Follow-up sent", "Nachfrage gesendet", "تم إرسال متابعة"],
  notSent: ["No confirmed follow-up", "Keine bestätigte Nachfrage", "لا توجد متابعة مؤكدة"],
  sendCount: ["{n} confirmed sends", "{n} bestätigte Sendungen", "{n} عملية إرسال مؤكدة"],
  singleSend: ["1 confirmed send", "1 bestätigter Versand", "عملية إرسال مؤكدة واحدة"],
  lastSent: ["Last recorded send: {date}", "Letzter erfasster Versand: {date}", "آخر إرسال مسجل: {date}"],
  monthlyVolume: ["Applications per month", "Bewerbungen pro Monat", "طلبات التوظيف لكل شهر"],
  monthlyVolumeNote: ["Confirmed applications by calendar month.", "Bestätigte Bewerbungen nach Kalendermonat.", "الطلبات المؤكدة حسب الشهر."],
  year: ["Year", "Jahr", "السنة"],
  yearTotal: ["Applications in the selected year", "Bewerbungen im ausgewählten Jahr", "الطلبات في السنة المحددة"],
  unknownMonthCount: ["Applications with unknown submission dates: {n}", "Bewerbungen mit unbekanntem Bewerbungsdatum: {n}", "الطلبات ذات تاريخ التقديم غير المعروف: {n}"],
  monthly: ["Monthly application history", "Bewerbungen nach Monaten", "سجل الطلبات الشهري"],
  monthlyNote: ["Grouped by submission month, using current status.", "Nach Bewerbungsmonat gruppiert, mit aktuellem Status.", "مرتبة حسب شهر التقديم مع الحالة الحالية."],
  month: ["Month", "Monat", "الشهر"],
  waiting: ["How long applications have been pending", "Wie lange Bewerbungen ausstehen", "مدة انتظار الرد على الطلبات"],
  waitingNote: ["Days since submission for applications currently pending.", "Tage seit dem Versand der noch ausstehenden Bewerbungen.", "عدد الأيام منذ تقديم الطلبات التي ما زالت قيد الانتظار."],
  age14: ["0–14 days", "0–14 Tage", "من 0 إلى 14 يومًا"],
  age30: ["15–30 days", "15–30 Tage", "من 15 إلى 30 يومًا"],
  age60: ["31–60 days", "31–60 Tage", "من 31 إلى 60 يومًا"],
  ageOlder: ["61+ days", "61+ Tage", "61 يومًا فأكثر"],
  ageUnknown: ["Date unknown or in the future", "Datum unbekannt oder in der Zukunft", "تاريخ غير معروف أو مستقبلي"],
  activeProcesses: ["Active selection processes", "Laufende Auswahlverfahren", "إجراءات الاختيار الجارية"],
  noProcesses: ["No active positive selection stages.", "Keine laufenden positiven Auswahlstufen.", "لا توجد مراحل اختيار إيجابية جارية."],
  offers: ["Offers and acceptances", "Angebote und Annahmen", "عروض العمل وقبولها"],
  noOffers: ["No current offers or acceptances recorded.", "Keine aktuellen Angebote oder Annahmen erfasst.", "لا توجد عروض حالية أو قبولات مسجلة."],
  registry: ["Applications", "Bewerbungen", "طلبات التوظيف"],
  search: ["Search applications", "Bewerbungen durchsuchen", "البحث في الطلبات"],
  searchHint: ["Employer, role, location or ID", "Arbeitgeber, Stelle, Ort oder Kennung", "جهة العمل أو الوظيفة أو الموقع أو المعرّف"],
  status: ["Status", "Status", "الحالة"],
  followup: ["Follow-up", "Nachfrage", "المتابعة"],
  allStatuses: ["All statuses", "Alle Status", "جميع الحالات"],
  allMonths: ["All months", "Alle Monate", "جميع الأشهر"],
  allFollowups: ["All follow-ups", "Alle Nachfragen", "جميع المتابعات"],
  id: ["ID", "Kennung", "المعرّف"],
  employer: ["Employer", "Arbeitgeber", "جهة العمل"],
  role: ["Role and location", "Stelle und Arbeitsort", "الوظيفة والموقع"],
  submitted: ["Submitted", "Beworben am", "تاريخ التقديم"],
  details: ["Details", "Details", "التفاصيل"],
  posting: ["Job posting", "Stellenanzeige", "إعلان الوظيفة"],
  files: ["Submitted files", "Gesendete Unterlagen", "المستندات المرسلة"],
  reference: ["Reference: {ref}", "Kennziffer: {ref}", "الرقم المرجعي: {ref}"],
  unknown: ["Unknown", "Unbekannt", "غير معروف"],
  previous: ["Previous", "Zurück", "السابق"],
  next: ["Next", "Weiter", "التالي"],
  matches: ["{n} matches", "{n} Treffer", "{n} نتيجة"],
  page: ["Page {n} of {max}", "Seite {n} von {max}", "الصفحة {n} من {max}"],
  noMatches: ["No applications match these filters.", "Keine Bewerbungen entsprechen diesen Filtern.", "لا توجد طلبات تطابق هذه الفلاتر."],
  footer: ["This dashboard reads your local tracker. It refreshes automatically while open.", "Diese Übersicht liest deine lokale Bewerbungsliste und aktualisiert sich automatisch, solange sie geöffnet ist.", "تقرأ لوحة المتابعة سجلك المحلي وتتحدّث تلقائيًا ما دامت مفتوحة."],
  preliminary_positive: ["Preliminary interest", "Erstes Interesse", "اهتمام مبدئي"],
  interview_invited: ["Interview invitation", "Einladung zum Gespräch", "دعوة إلى مقابلة"],
  interview_scheduled: ["Interview scheduled", "Gespräch vereinbart", "تم تحديد موعد المقابلة"],
  interview_completed: ["Interview completed", "Gespräch geführt", "تمت المقابلة"],
  offer_received: ["Offer received", "Angebot erhalten", "تم استلام عرض"],
  offer_accepted: ["Offer accepted", "Angebot angenommen", "تم قبول العرض"],
  withdrawn: ["Withdrawn", "Zurückgezogen", "تم سحب الطلب"],
  closed_other: ["Other closed", "Sonst. abgeschlossen", "مغلق لسبب آخر"],
};

const languageIndex = {en: 0, de: 1, ar: 2};
const browserLanguage = navigator.language.split("-")[0];
const requestedLanguage = new URLSearchParams(location.search).get("lang");
let language = Object.hasOwn(languageIndex, requestedLanguage) ? requestedLanguage
  : Object.hasOwn(languageIndex, browserLanguage) ? browserLanguage : "en";
let snapshot = null;
let connection = "loading";
let etag = "";
let refreshing = false;
let page = 0;
const pageSize = 25;

const statuses = ["pending", "preliminary_positive", "interview_invited", "interview_scheduled",
  "interview_completed", "offer_received", "offer_accepted", "rejected", "withdrawn", "closed_other"];
const positive = new Set(["preliminary_positive", "interview_invited", "interview_scheduled",
  "interview_completed", "offer_received"]);
const groups = ["pending", "active", "rejected", "accepted", "closed"];
const colors = {pending: "#507eaa", active: "#319987", rejected: "#bb5062", accepted: "#176b4f", closed: "#8492a2"};
const get = id => document.getElementById(id);
const t = (key, values = {}) => copy[key][languageIndex[language]].replace(/\{(\w+)\}/g, (_, field) => values[field]);
const n = value => new Intl.NumberFormat(language).format(value);
const pct = (value, total) => total ? value / total : 0;
const percent = (value, total) => new Intl.NumberFormat(language, {style: "percent", maximumFractionDigits: 1}).format(pct(value, total));

function node(tag, value = "", className = "") {
  const element = document.createElement(tag);
  element.textContent = value;
  if (className) element.className = className;
  return element;
}

function empty(key) {
  return node("div", t(key), "empty");
}

function clear(id) {
  const el = get(id);
  el.replaceChildren();
  return el;
}

function day(value) {
  if (!value) return t("unknown");
  return new Intl.DateTimeFormat(language, {dateStyle: "medium", timeZone: "UTC"})
    .format(new Date(value.slice(0, 10) + "T00:00:00Z"));
}

function monthLabel(value) {
  if (!value) return t("unknown");
  return new Intl.DateTimeFormat(language, {year: "numeric", month: "long", timeZone: "UTC"})
    .format(new Date(value + "-01T00:00:00Z"));
}

function applicationsByMonth(rows) {
  const months = new Map();
  for (const app of rows) {
    const month = app.submitted_at?.slice(0, 7) || "";
    if (!months.has(month)) months.set(month, []);
    months.get(month).push(app);
  }
  return months;
}

function renderMonthlyVolume(byMonth) {
  const currentYear = snapshot.as_of.slice(0, 4);
  const recordedYears = [...new Set([...byMonth.keys()].filter(Boolean).map(month => month.slice(0, 4)))].sort();
  const years = [...new Set([...recordedYears, currentYear])].sort().reverse();
  const select = get("volume-year");
  const previous = select.value;
  const yearFormat = new Intl.NumberFormat(language, {useGrouping: false});
  setOptions("volume-year", years.map(year => [year, yearFormat.format(Number(year))]));
  if (!years.includes(previous)) select.value = recordedYears.at(-1) || currentYear;
  select.disabled = false;

  const months = Array.from({length: 12}, (_, index) => select.value + "-" + String(index + 1).padStart(2, "0"));
  const counts = months.map(month => byMonth.get(month)?.length || 0);
  const largest = Math.max(1, ...counts);
  const total = counts.reduce((sum, count) => sum + count, 0);
  get("volume-total").textContent = n(total);
  const chart = clear("volume-chart");
  const shortMonth = new Intl.DateTimeFormat(language, {month: "short", timeZone: "UTC"});
  for (const [index, month] of months.entries()) {
    const column = node("li", "", "volume-column");
    column.dataset.month = month;
    column.title = monthLabel(month) + " · " + n(counts[index]);
    const track = node("div", "", "volume-track");
    const count = node("strong", n(counts[index]), "volume-count");
    const bar = node("span", "", "volume-bar");
    bar.style.setProperty("--share", (counts[index] / largest * 100) + "%");
    bar.append(count);
    track.append(bar);
    column.append(track, node("span", shortMonth.format(new Date(month + "-01T00:00:00Z")), "volume-month"));
    chart.append(column);
  }
  const unknown = byMonth.get("")?.length || 0;
  get("volume-unknown").hidden = unknown === 0;
  get("volume-unknown").textContent = t("unknownMonthCount", {n: n(unknown)});
}

function groupFor(status) {
  if (positive.has(status)) return "active";
  if (status === "offer_accepted") return "accepted";
  if (status === "withdrawn" || status === "closed_other") return "closed";
  return status;
}

function grouped(rows) {
  const counts = Object.fromEntries(groups.map(group => [group, 0]));
  for (const app of rows) counts[groupFor(app.status)]++;
  return counts;
}

function statusPill(status) {
  return node("span", t(status), "pill " + groupFor(status));
}

function meter(value, total, color) {
  const container = node("div", "", "meter");
  const fill = node("span");
  fill.style.width = (pct(value, total) * 100) + "%";
  fill.style.setProperty("--color", color);
  container.append(fill);
  container.setAttribute("aria-hidden", "true");
  return container;
}

function meterRow(label, value, total, color) {
  const row = node("div", "", "meter-row");
  const head = node("div");
  head.append(node("span", label), node("strong", n(value)));
  row.append(head, meter(value, total, color));
  return row;
}

function renderConnection() {
  const el = get("connection");
  el.textContent = t(connection);
  el.className = "connection " + connection;
}

function translate() {
  document.documentElement.lang = language;
  document.documentElement.dir = language === "ar" ? "rtl" : "ltr";
  document.title = t("brand");
  for (const el of document.querySelectorAll("[data-i18n]")) el.textContent = t(el.dataset.i18n);
  for (const el of document.querySelectorAll("[data-i18n-placeholder]")) el.placeholder = t(el.dataset.i18nPlaceholder);
  for (const el of document.querySelectorAll("[data-i18n-aria]")) el.setAttribute("aria-label", t(el.dataset.i18nAria));
  get("language").setAttribute("aria-label", t("language"));
  get("language").value = language;
  renderConnection();
}

function renderOverview() {
  const report = snapshot.summary;
  const total = report.applications;
  get("total").textContent = n(total);
  get("unique").textContent = t("unique", {n: n(report.unique_applied_vacancies), r: n(report.researched_vacancies)});
  get("updated").textContent = snapshot.updated_at
    ? t("updated", {date: new Intl.DateTimeFormat(language, {dateStyle: "medium", timeStyle: "short"}).format(new Date(snapshot.updated_at))})
    : t("neverUpdated");
  const counts = grouped(snapshot.applications);
  const kpis = clear("kpis");
  for (const group of groups) {
    const tile = node("div", "", "kpi");
    tile.style.setProperty("--color", colors[group]);
    tile.append(node("strong", n(counts[group])), node("div", t(group), "kpi-label"),
      node("small", t("share", {p: percent(counts[group], total)})));
    kpis.append(tile);
  }
}

function renderAttention() {
  const container = clear("attention");
  let any = false;
  for (const group of ["overdue", "today", "upcoming", "undated", "on_hold"]) {
    const tasks = snapshot.attention[group];
    if (!tasks.length) continue;
    any = true;
    const section = node("section", "", "action-group " + group);
    section.append(node("h3", t(group) + " · " + n(tasks.length)));
    for (const task of tasks) {
      const item = node("article", "", "action-item");
      const heading = node("div", "", "action-line");
      let due = task.due_at ? day(task.due_at) : t("undated");
      if (task.due_at?.includes("T")) {
        due += " · " + task.due_at.slice(11, 16);
        if (task.timezone) due += " (" + task.timezone + ")";
      }
      heading.append(node("strong", task.kind.replaceAll("_", " ")), node("bdi", due, "muted"));
      item.append(heading, node("div", task.employer + " · " + task.title),
        node("div", task.reason, "detail reason"));
      section.append(item);
    }
    container.append(section);
  }
  if (!any) container.append(empty("noActions"));
}

function processItem(app, withDate = false) {
  const item = node("div", "", withDate ? "recent-item" : "process-item");
  const heading = node("div", "", "action-line");
  heading.append(node("b", app.employer), withDate ? node("span", day(app.submitted_at), "muted") : statusPill(app.status));
  item.append(heading, node("div", app.title), node("div", app.worksite, "detail"));
  return item;
}

function renderProcesses() {
  const rows = snapshot.applications;
  const recent = clear("recent");
  const dated = rows.filter(app => app.submitted_at);
  for (const app of dated.slice(0, 4)) recent.append(processItem(app, true));
  if (!dated.length) recent.append(empty(rows.length ? "ageUnknown" : "noApplications"));

  const processes = clear("processes");
  const active = rows.filter(app => positive.has(app.status));
  for (const app of active) processes.append(processItem(app));
  if (!active.length) processes.append(empty("noProcesses"));

  const offers = clear("offers");
  const counts = snapshot.summary.by_current_status;
  const metrics = node("div", "", "offer-metrics");
  for (const status of ["offer_received", "offer_accepted"]) {
    const item = node("div");
    item.append(node("strong", n(counts[status] || 0)), node("span", t(status)));
    metrics.append(item);
  }
  offers.append(metrics);
  const offerRows = rows.filter(app => ["offer_received", "offer_accepted"].includes(app.status));
  for (const app of offerRows) offers.append(processItem(app));
  if (!offerRows.length) offers.append(empty("noOffers"));
}

function renderAnalytics() {
  const rows = snapshot.applications;
  const counts = grouped(rows);
  const distribution = clear("distribution");
  const legend = clear("legend");
  for (const group of groups) {
    const segment = node("span");
    segment.style.width = (pct(counts[group], rows.length) * 100) + "%";
    segment.style.setProperty("--color", colors[group]);
    distribution.append(segment);
    const item = node("div", "", "legend-item");
    item.style.setProperty("--color", colors[group]);
    item.append(node("span", t(group)), node("strong", n(counts[group])));
    legend.append(item);
  }

  const followups = clear("followups");
  const sent = rows.filter(app => app.followups_sent > 0).length;
  const metric = node("div", "", "coverage-number");
  metric.append(node("strong", percent(sent, rows.length)),
    node("span", t("coverage", {n: n(sent), total: n(rows.length)})));
  followups.append(metric, meterRow(t("sent"), sent, rows.length, colors.active),
    meterRow(t("notSent"), rows.length - sent, rows.length, colors.closed));

  const byMonth = applicationsByMonth(rows);
  renderMonthlyVolume(byMonth);
  const monthly = clear("monthly");
  for (const [month, applications] of [...byMonth].sort(([a], [b]) => b.localeCompare(a))) {
    const row = node("tr");
    const byStatus = grouped(applications);
    row.append(node("td", monthLabel(month)));
    for (const count of [applications.length, ...groups.map(group => byStatus[group])]) row.append(node("td", n(count), "number"));
    monthly.append(row);
  }
  if (!byMonth.size) {
    const row = node("tr");
    const cell = node("td", t("noApplications"), "empty");
    cell.colSpan = 7;
    row.append(cell);
    monthly.append(row);
  }

  const age = clear("age");
  const pending = rows.filter(app => app.status === "pending");
  const buckets = {age14: 0, age30: 0, age60: 0, ageOlder: 0, ageUnknown: 0};
  for (const app of pending) {
    const days = app.submitted_at
      ? (Date.parse(snapshot.as_of) - Date.parse(app.submitted_at.slice(0, 10))) / 86400000
      : -1;
    const bucket = days < 0 ? "ageUnknown" : days <= 14 ? "age14" : days <= 30 ? "age30" : days <= 60 ? "age60" : "ageOlder";
    buckets[bucket]++;
  }
  for (const [key, count] of Object.entries(buckets)) age.append(meterRow(t(key), count, pending.length, colors.pending));
}

function setOptions(id, choices) {
  const select = get(id);
  const current = select.value;
  select.replaceChildren();
  for (const [value, label] of choices) {
    const option = node("option", label);
    option.value = value;
    select.append(option);
  }
  if (choices.some(([value]) => value === current)) select.value = current;
}

function renderFilters() {
  setOptions("status-filter", [["", t("allStatuses")], ...statuses.map(s => [s, t(s)])]);
  const months = [...new Set((snapshot?.applications || []).map(app => app.submitted_at?.slice(0, 7) || "unknown"))]
    .sort((a, b) => b.localeCompare(a));
  setOptions("month-filter", [["", t("allMonths")], ...months.map(month => [month, monthLabel(month === "unknown" ? "" : month)])]);
  setOptions("followup-filter", [["", t("allFollowups")], ["sent", t("sent")], ["not-sent", t("notSent")]]);
}

function applicationRow(app) {
  const row = node("tr");
  row.append(node("td", app.id), node("td", app.employer));
  const role = node("td");
  role.append(node("b", app.title), node("div", app.worksite, "detail"));
  row.append(role, node("td", day(app.submitted_at)));
  const status = node("td");
  status.append(statusPill(app.status));
  row.append(status);
  const followup = node("td");
  if (app.followups_sent) {
    followup.append(node("span", t("sent"), "pill active"),
      node("div", app.followups_sent === 1 ? t("singleSend") : t("sendCount", {n: n(app.followups_sent)}), "detail"),
      node("div", t("lastSent", {date: day(app.last_followup_at)}), "detail"));
  } else {
    followup.append(node("span", t("notSent"), "detail"));
  }
  row.append(followup);

  const detail = node("td");
  const link = node("a", t("posting"));
  link.href = app.url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  detail.append(link);
  if (app.reference) detail.append(node("div", t("reference", {ref: app.reference}), "detail"));
  if (app.submitted_files.length) {
    const files = node("details");
    files.append(node("summary", t("files")));
    const list = node("ul", "", "file-list");
    for (const file of app.submitted_files) {
      const item = node("li");
      const download = node("a", file);
      download.href = "file?" + new URLSearchParams({application: app.id, path: file});
      download.download = "";
      item.append(download);
      list.append(item);
    }
    files.append(list);
    detail.append(files);
  }
  row.append(detail);
  ["id", "employer", "role", "submitted", "status", "followup", "details"].forEach((key, index) => {
    row.cells[index].dataset.label = t(key);
  });
  return row;
}

function renderRegistry(allForPrint = false) {
  const search = get("search").value.trim().toLocaleLowerCase(language);
  const status = get("status-filter").value;
  const month = get("month-filter").value;
  const followup = get("followup-filter").value;
  const rows = (snapshot?.applications || []).filter(app =>
    (!status || app.status === status) &&
    (!month || (app.submitted_at?.slice(0, 7) || "unknown") === month) &&
    (!followup || (followup === "sent" ? app.followups_sent > 0 : app.followups_sent === 0)) &&
    (!search || [app.id, app.employer, app.title, app.worksite, app.reference || "", t(app.status)]
      .join(" ").toLocaleLowerCase(language).includes(search)));
  const maxPage = Math.max(0, Math.ceil(rows.length / pageSize) - 1);
  page = Math.min(page, maxPage);
  const tbody = clear("applications");
  const visible = allForPrint ? rows : rows.slice(page * pageSize, (page + 1) * pageSize);
  for (const app of visible) tbody.append(applicationRow(app));
  if (!rows.length) {
    const tr = node("tr");
    const td = node("td", t(snapshot?.applications.length ? "noMatches" : "noApplications"), "empty");
    td.colSpan = 7;
    tr.append(td);
    tbody.append(tr);
  }
  get("registry-count").textContent = t("matches", {n: n(rows.length)});
  get("page-info").textContent = t("page", {n: n(page + 1), max: n(maxPage + 1)});
  get("previous").disabled = page === 0;
  get("next").disabled = page === maxPage;
}

function render() {
  translate();
  renderFilters();
  if (snapshot) {
    renderOverview();
    renderAttention();
    renderProcesses();
    renderAnalytics();
  }
  renderRegistry();
}

async function refresh() {
  if (refreshing) return;
  refreshing = true;
  try {
    const headers = etag ? {"If-None-Match": etag} : {};
    const response = await fetch("api", {cache: "no-store", headers});
    if (response.status !== 304) {
      if (!response.ok) throw new Error("Tracker unavailable");
      snapshot = await response.json();
      etag = response.headers.get("ETag") || "";
      render();
    }
    connection = "live";
  } catch {
    connection = snapshot ? "offline" : "unavailable";
  } finally {
    refreshing = false;
    renderConnection();
  }
}

get("language").addEventListener("change", event => {
  language = event.target.value;
  const url = new URL(location.href);
  url.searchParams.set("lang", language);
  history.replaceState(null, "", url);
  render();
});
get("volume-year").addEventListener("change", () => {
  if (snapshot) renderMonthlyVolume(applicationsByMonth(snapshot.applications));
});
for (const id of ["search", "status-filter", "month-filter", "followup-filter"]) {
  get(id).addEventListener(id === "search" ? "input" : "change", () => {
    page = 0;
    renderRegistry();
  });
}
get("previous").addEventListener("click", () => { page = Math.max(0, page - 1); renderRegistry(); });
get("next").addEventListener("click", () => { page++; renderRegistry(); });
get("refresh").addEventListener("click", refresh);
get("print").addEventListener("click", () => window.print());
window.addEventListener("beforeprint", () => renderRegistry(true));
window.addEventListener("afterprint", () => renderRegistry());
document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); });
render();
refresh();
setInterval(refresh, 3000);
