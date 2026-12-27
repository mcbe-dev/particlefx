const atlas = batch.items,
  storage = "mcfx-review-" + batch.id,
  options = ["미정", "승인", "수정", "거절"];
let ix = 0,
  notes = {},
  category = "전체",
  status = "전체 판정";
function matchingNotes(source) {
  const found = {};
  for (const a of atlas) {
    const r = source?.[a.identifier] ?? source?.[a.name];
    if (!r || r.revision !== a.revision) continue;
    if (![0, 1, 2, 3].includes(r.v) || typeof r.text !== "string") throw Error();
    const codes = r.reasons ?? [];
    if (!Array.isArray(codes) || new Set(codes).size !== codes.length ||
        codes.some(code => typeof code !== "string" || !batch.reasons[code]?.verdicts?.includes(options[r.v])))
      throw Error();
    found[a.identifier] = { ...r, reasons: codes };
  }
  return found;
}
try {
  const data = JSON.parse(localStorage.getItem(storage));
  if (data) {
    notes = matchingNotes(data.notes);
    ix = Math.max(
      0,
      atlas.findIndex((a) => a.identifier === data.active || a.name === data.active),
    );
  }
} catch {}
if (batch.annotations) {
  $("opinion").placeholder = "바꿀 분류, 번역 또는 설명을 적어 주세요.";
}
const record = (i) => notes[atlas[i].identifier] || { v: 0, text: "", revision: atlas[i].revision };
let savedLocally = false;
const votes = Array.from($("votes").children),
  count = (v) => atlas.filter((a, i) => record(i).v === v).length;
function save() {
  const n = atlas.length - count(0);
  $("done").textContent = n + " / " + atlas.length;
  $("track").firstElementChild.style.width = (n / atlas.length) * 100 + "%";
  try {
    localStorage.setItem(
      storage,
      JSON.stringify({ notes, active: atlas[ix].identifier }),
    );
    savedLocally = true;
    $("saved").textContent = "이 브라우저에 자동 저장됨";
  } catch {
    savedLocally = false;
    $("saved").textContent = "저장 불가 · 닫기 전에 결과에서 백업하세요";
  }
}
function mark() {
  const r = record(ix);
  votes.forEach((b, i) => b.setAttribute("aria-pressed", r.v === i + 1));
  $("rationale").hidden = batch.annotations || !r.v;
  $("reasons").replaceChildren();
  for (const [code, reason] of Object.entries(batch.reasons)) {
    if (!reason.verdicts.includes(options[r.v])) continue;
    const button = document.createElement("button");
    button.textContent = reason.label;
    button.dataset.reason = code;
    button.setAttribute("aria-pressed", r.reasons.includes(code));
    button.onclick = () => {
      if (r.reasons.includes(code)) r.reasons = r.reasons.filter(item => item !== code);
      else r.reasons.push(code);
      button.setAttribute("aria-pressed", r.reasons.includes(code));
      save();
    };
    $("reasons").append(button);
  }
  $("opinion").hidden = r.v < (batch.annotations ? 2 : 1);
  $("opinion").value = r.text;
  save();
}
votes.forEach(
  (b, i) =>
    (b.onclick = () => {
      const r = record(ix);
      const next = r.v === i + 1 ? 0 : i + 1;
      if (!batch.annotations && (r.v === 1) !== (next === 1)) {
        // Keep praise and change requests separate even after switching the vote.
        const previous = r.otherText;
        r.otherText = r.text;
        r.text = typeof previous === "string" ? previous : "";
      }
      if (!next || next === 1 || r.v === 1) r.reasons = [];
      r.reasons ??= [];
      r.v = next;
      notes[atlas[ix].identifier] = r;
      mark();
      if (!$("opinion").hidden) $("opinion").scrollIntoView({ block: "nearest" });
    }),
);
$("opinion").oninput = (e) => {
  record(ix).text = e.target.value;
  save();
};
document.addEventListener("keydown", (event) => {
  if (
    event.defaultPrevented || event.repeat || event.isComposing ||
    event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
    !$("sheet").open || $("sheet").classList.contains("adjust") ||
    $("library").open || $("report").open || !$("canvas-files").hidden ||
    event.target.isContentEditable || event.target.closest?.("input, textarea, select")
  ) return;
  const button = votes.find((b) => b.getAttribute("aria-keyshortcuts") === event.key);
  if (!button) return;
  event.preventDefault();
  button.click();
});
function controls() {
  $("freeze").textContent = playing ? "일시정지" : "재생";
  $("slow").textContent = look.pace + "×";
}
function jump(i) {
  ix = (i + atlas.length) % atlas.length;
  const a = atlas[ix];
  select(PARTICLES[ix]);
  $("serial").textContent = "#" + String(a.number).padStart(3, "0");
  $("school").textContent =
    a.origin === a.group ? a.group : a.origin + " · " + a.group;
  $("ko").textContent = a.title;
  $("keyname").textContent = identifier;
  $("reference").hidden = !a.url;
  $("reference").textContent = a.ref + " ↗";
  $("reference").href = a.url;
  $("explain").textContent = a.desc;
  const m = a.metadata, box = $("annotationBody");
  $("annotation").open = !!batch.annotations;
  box.replaceChildren();
  const field = (label, value) => {
    const p = document.createElement("p"), b = document.createElement("b");
    b.textContent = label;
    p.append(b, document.createTextNode(value));
    box.append(p);
  };
  if (m) {
    field(m.name.en, m.description.en);
    if (a.title !== m.name.ko || a.desc !== m.description.ko) field(m.name.ko, m.description.ko);
    field("스타일", a.styles.join(" · "));
    for (const [key, label] of Object.entries({ purpose:"용도", placement:"위치", shape:"형태",
      motion:"동작", element:"소재", color:"색상" })) field(label, m[key].join(" · ") || "—");
    if (m.origin) field("발생점", m.origin);
    field("키워드", [...m.keywords.en, ...m.keywords.ko].join(" · "));
    field("학습 포인트", m.learning.ko);
    field("Technique", m.learning.en);
  } else {
    field("분류 미등록", "기존 초안입니다. 승인 반영 전에 분류 파일과 함께 다시 검토하세요.");
  }
  $("review").scrollTop = 0;
  mark();
  controls();
}
$("backone").onclick = () => jump(ix - 1);
$("forward").onclick = () => jump(ix + 1);
$("todo").onclick = () => {
  for (let j = 1; j <= atlas.length; j++) {
    const target = (ix + j) % atlas.length;
    if (!record(target).v) return jump(target);
  }
  $("results").click();
};
$("freeze").onclick = () => {
  toggle();
  controls();
};
$("again").onclick = () => {
  playing = true;
  rebuild();
  head();
  controls();
};
$("slow").onclick = () => {
  look.pace = { 1: 0.5, 0.5: 0.25, 0.25: 2, 2: 1 }[look.pace];
  panel();
  controls();
};
$("tune").onclick = () => {
  $("sheet").classList.add("adjust");
  panel();
};
$("close").onclick = () => {
  $("sheet").classList.remove("adjust");
  controls();
  $("tune").focus({ preventScroll: true });
};
$("close").title = "검토로 돌아가기";
for (const d of [$("report"), $("library")])
  d.querySelector("button").onclick = () => d.close();
function buttons(id, labels, active, fn) {
  $(id).replaceChildren(
    ...labels.map((l) => {
      const b = document.createElement("button");
      b.textContent = l;
      b.setAttribute("aria-pressed", active === l);
      b.onclick = () => {
        fn(l);
        list();
      };
      return b;
    }),
  );
}
function list() {
  const groups = new Set(atlas.map((a) => a.group));
  const revisions = groups.delete("수정안") ? ["수정안"] : [];
  buttons(
    "schools",
    ["전체", ...revisions, ...groups],
    category,
    (v) => (category = v),
  );
  buttons("states", ["전체 판정", ...options], status, (v) => (status = v));
  const q = $("query").value.trim().toLowerCase(),
    box = $("choices");
  box.replaceChildren();
  atlas.forEach((a, i) => {
    const v = options[record(i).v];
    if (
      (category !== "전체" && a.group !== category) ||
      (status !== "전체 판정" && status !== v)
    )
      return;
    if (
      q &&
      !(
        [a.identifier, a.title, a.origin, a.ref, a.desc, a.styles, JSON.stringify(a.metadata)]
          .join(" ")
          .toLowerCase()
          .includes(q) || Number(q) === a.number
      )
    )
      return;
    const b = document.createElement("button");
    b.setAttribute("aria-current", ix === i);
    b.textContent = String(a.number).padStart(3, "0") + "　" + a.title;
    const s = document.createElement("small");
    s.textContent = v;
    b.append(s);
    b.onclick = () => {
      $("library").close();
      jump(i);
    };
    box.append(b);
  });
  if (!box.children.length) box.textContent = "조건에 맞는 시안이 없습니다.";
}
$("query").oninput = list;
$("catalog").onclick = () => {
  list();
  $("library").showModal();
  $("choices")
    .querySelector("[aria-current=true]")
    ?.scrollIntoView({ block: "center" });
};
$("results").onclick = () => {
  $("counts").textContent = options
    .map((o, i) => o + " " + count(i))
    .join("　");
  const result = {};
  atlas.forEach((a, i) => {
    const r = record(i);
    if (!r.v) return;
    const vote = { verdict: options[r.v], revision: a.revision };
    if ((!batch.annotations || r.v >= 2) && r.text.trim()) vote.note = r.text.trim();
    if (!batch.annotations && r.reasons?.length) vote.reasons = r.reasons;
    result[a.identifier] = vote;
  });
  $("summary").value = JSON.stringify(batch.annotations ? { annotations: result } : result, null, 2);
  $("copyhint").textContent = batch.annotations ? "분류와 번역에 대한 검토입니다. 파티클 승인과 별개입니다." :
    "복사가 안 되면 아래 내용을 길게 눌러 복사하세요.";
  $("report").showModal();
};
$("selectall").onclick = () => {
  $("summary").focus();
  $("summary").select();
};
$("copyall").onclick = async () => {
  try {
    await navigator.clipboard.writeText($("summary").value);
  } catch {
    $("selectall").click();
    try {
      if (!document.execCommand("copy")) return;
    } catch {
      return;
    }
  }
  $("copyhint").textContent = "결과를 복사했습니다.";
};
function download(kind, body) {
  const link = document.createElement("a");
  link.download = batch.id + "-" + kind + ".json";
  link.href = URL.createObjectURL(
    new Blob([body], { type: "application/json;charset=utf-8" }),
  );
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
}
$("exportJson").onclick = () => download("results", $("summary").value);
$("backup").onclick = () =>
  download("backup", JSON.stringify({ id: storage, notes }, null, 2));
$("restoreall").onclick = () => $("upload").click();
$("upload").onchange = async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  e.target.value = "";
  try {
    const data = JSON.parse(await file.text());
    if (data.id !== storage || !data.notes) throw Error();
    const restored = matchingNotes(data.notes);
    if (!Object.keys(restored).length) return alert("현재 시안과 일치하는 판정이 없습니다.");
    if (
      !confirm(
        "백업에 있는 항목의 판정과 의견을 덮어쓸까요? 나머지는 유지합니다.",
      )
    )
      return;
    Object.assign(notes, restored);
    mark();
    $("report").close();
    $("results").click();
  } catch {
    alert("이 도감의 JSON 백업 파일을 선택하세요.");
  }
};
$("batchName").textContent = batch.title;
look.mode = "four";
jump(ix);
// Keep the current scene, playback settings and selection across additions.
// Read the same embedded data as a downloaded copy without running its scripts.
async function refreshQueue() {
  const res = await fetch("/version", { cache: "no-store" });
  if (!res.ok || (await res.text()) === batch.version) return;
  const busy = () => !savedLocally || $("report").open || $("library").open ||
    $("sheet").classList.contains("adjust") || document.activeElement === $("opinion");
  if (busy()) {
    $("updates").textContent = " · 새 목록 대기 중";
    return;
  }
  const page = await (await fetch("/", { cache: "no-store" })).text();
  const readData = (prefix, end) => {
    const start = page.indexOf(prefix);
    if (start < 0) return null;
    return JSON.parse(page.slice(start + prefix.length, page.indexOf(end, start)));
  };
  const next = readData("const batch=", ";\nconst atlas");
  if (!next) return location.reload();
  const data = readData("const PARTICLES = ", ";<\/script>");
  const older = new Map(atlas.map((a, i) => [a.identifier, i]));
  const fresh = await Promise.all(next.items.map(async (a, i) => {
    const previous = older.get(a.identifier);
    if (previous !== undefined && atlas[previous].revision === a.revision)
      return PARTICLES[previous];
    const entry = data[i];
    await loadImages(entry);
    shelve(entry, watcher);
    return entry;
  }));
  if (busy()) return;
  const current = fresh.indexOf(PARTICLES[ix]);
  const active = atlas[ix].identifier;
  const remaining = new Set(next.items.map((a) => a.identifier));
  const successor = atlas.slice(ix + 1).find((a) => remaining.has(a.identifier));
  batch.version = next.version;
  PARTICLES.splice(0, PARTICLES.length, ...fresh);
  atlas.splice(0, atlas.length, ...next.items);
  notes = matchingNotes(notes);
  if (!atlas.some((a) => a.group === category)) category = "전체";
  if (current >= 0) {
    ix = current;
    $("serial").textContent = "#" + String(atlas[ix].number).padStart(3, "0");
    save();
  } else {
    const target = remaining.has(active) ? active : successor?.identifier;
    const replacement = atlas.findIndex((a) => a.identifier === target);
    jump(replacement < 0 ? Math.max(0, atlas.findIndex((a, i) => !record(i).v)) : replacement);
  }
  $("updates").textContent = " · 목록 갱신됨";
}
if (batch.version && location.protocol === "http:" && location.hostname === "127.0.0.1") {
  let syncing = false;
  setInterval(async () => {
    if (document.hidden || syncing) return;
    syncing = true;
    try {
      await refreshQueue();
    } catch {
      $("updates").textContent = " · 연결 대기 중";
    } finally {
      syncing = false;
    }
  }, 8000);
}
