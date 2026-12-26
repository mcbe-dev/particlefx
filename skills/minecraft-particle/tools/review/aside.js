const atlas = batch.items,
  storage = "mcfx-review-" + batch.id,
  options = ["미정", "승인", "수정", "거절"];
let ix = 0,
  notes = {},
  category = "전체",
  status = "전체 판정";
try {
  const data = JSON.parse(localStorage.getItem(storage));
  if (data) {
    notes = data.notes;
    ix = Math.max(
      0,
      atlas.findIndex((a) => a.name === data.active),
    );
  }
} catch {}
const record = (i) => notes[atlas[i].name] || { v: 0, text: "" };
const votes = Array.from($("votes").children),
  count = (v) => atlas.filter((a, i) => record(i).v === v).length;
function save() {
  const n = atlas.length - count(0);
  $("done").textContent = n + " / " + atlas.length;
  $("track").firstElementChild.style.width = (n / atlas.length) * 100 + "%";
  try {
    localStorage.setItem(
      storage,
      JSON.stringify({ notes, active: atlas[ix].name }),
    );
    $("saved").textContent = "이 브라우저에 자동 저장됨";
  } catch {
    $("saved").textContent = "저장 불가 · 닫기 전에 결과에서 백업하세요";
  }
}
function mark() {
  const r = record(ix);
  votes.forEach((b, i) => b.setAttribute("aria-pressed", r.v === i + 1));
  $("opinion").hidden = r.v < 2;
  $("opinion").value = r.text;
  save();
}
votes.forEach(
  (b, i) =>
    (b.onclick = () => {
      const r = record(ix);
      r.v = r.v === i + 1 ? 0 : i + 1;
      notes[atlas[ix].name] = r;
      mark();
      if (r.v >= 2) $("opinion").scrollIntoView({ block: "nearest" });
    }),
);
$("opinion").oninput = (e) => {
  record(ix).text = e.target.value;
  save();
};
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
  buttons(
    "schools",
    ["전체", ...new Set(atlas.map((a) => a.group))],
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
        [a.name, a.title, a.origin, a.ref, a.desc]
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
  const lines = [batch.title + " · " + atlas.length + "종"];
  for (const v of [1, 2, 3, 0]) {
    const ids = atlas.flatMap((_, i) =>
      record(i).v === v ? [atlas[i].number] : [],
    );
    if (ids.length) lines.push(options[v] + "　" + ids.join(", "));
  }
  atlas.forEach((a, i) => {
    const r = record(i);
    if (r.v >= 2 && r.text.trim())
      lines.push(a.number + "번 " + a.title + "　" + r.text.trim());
  });
  $("summary").value = lines.join("\n");
  $("copyhint").textContent =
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
function download(ext, body) {
  const link = document.createElement("a");
  link.download = batch.id + "." + ext;
  link.href = URL.createObjectURL(
    new Blob([body], { type: "text/plain;charset=utf-8" }),
  );
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
}
$("txt").onclick = () => download("txt", "\ufeff" + $("summary").value);
$("backup").onclick = () =>
  download("json", JSON.stringify({ id: storage, notes }, null, 2));
$("restoreall").onclick = () => $("upload").click();
$("upload").onchange = async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  e.target.value = "";
  try {
    const data = JSON.parse(await file.text());
    if (
      data.id !== storage ||
      !data.notes ||
      Object.entries(data.notes).some(
        ([k, r]) =>
          !atlas.some((a) => a.name === k) ||
          ![0, 1, 2, 3].includes(r.v) ||
          typeof r.text !== "string",
      )
    )
      throw Error();
    if (
      !confirm(
        "백업에 있는 항목의 판정과 의견을 덮어쓸까요? 나머지는 유지합니다.",
      )
    )
      return;
    Object.assign(notes, data.notes);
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
