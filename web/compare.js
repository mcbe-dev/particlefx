// Selection is independent of the active query, including searches across styles.
function compareEffects(entries, title, reducedMotion, keep) {
  const $ = id => document.getElementById(id);
  const mode = $("compareMode"), tray = $("compareTray"), open = $("compareOpen");
  const dialog = $("comparison"), grid = $("comparisonGrid"), time = $("compareTime");
  const play = $("comparePlay"), textures = $("compareTextures"), status = $("compareStatus");
  const selected = new Set(), byCard = new Map(entries.map(e => [e.card,e]));
  const canvas = document.createElement("canvas");
  let paint, rows = [], animation, playing = false, last = 0, generation = 0;
  const studio = createStudio(entries, title, keep);
  $("composeOpen").onclick = () => studio([...selected]);
  mode.hidden = false;

  function refresh() {
    const picks = $("picks");
    picks.replaceChildren();
    if (!selected.size) picks.textContent = "Select 2–4 effects";
    for (const entry of selected) {
      const b = document.createElement("button");
      b.textContent = title(entry) + " ×";
      b.setAttribute("aria-label", "Remove " + title(entry));
      b.onclick = () => toggle(entry);
      picks.append(b);
    }
    open.textContent = selected.size ? "Compare " + selected.size : "Compare";
    open.disabled = selected.size < 2;
    for (const entry of entries) {
      const card = entry.card;
      if (tray.hidden) card.removeAttribute("aria-pressed");
      else card.setAttribute("aria-pressed", selected.has(entry));
      card.disabled = selected.size === 4 && !selected.has(entry);
    }
  }
  function toggle(entry) {
    if (!selected.delete(entry) && selected.size < 4) selected.add(entry);
    refresh();
  }
  mode.onclick = () => {
    tray.hidden = !tray.hidden;
    if (tray.hidden) selected.clear();
    mode.setAttribute("aria-pressed", !tray.hidden);
    refresh();
  };
  $("compareExit").onclick = () => { mode.click(); mode.focus(); };
  $("shelf").addEventListener("click", event => {
    const entry = byCard.get(event.target.closest(".tile"));
    if (!entry || tray.hidden) return;
    event.stopPropagation();
    toggle(entry);
  }, true);

  function draw() {
    if (!dialog.open || !rows.length || grid.classList.contains("textures")) return;
    const seconds = time.valueAsNumber;
    time.style.setProperty("--at", (seconds / Number(time.max) * 100) + "%");
    $("compareClock").value = seconds.toFixed(2) + " s";
    const side = Math.min(640, Math.max(100, Math.round(rows[0].canvas.clientWidth * devicePixelRatio)));
    if (canvas.width !== side) canvas.width = canvas.height = side;
    for (const row of rows) {
      const frame = row.track.seek(seconds);
      frame.draw(paint, $("compareAngle").value);
      if (row.canvas.width !== side) row.canvas.width = row.canvas.height = side;
      row.canvas.getContext("2d").drawImage(canvas, 0, 0);
      const points = frame.shown.particles;
      const span = Math.max(0, ...[0,1,2].map(axis => {
        const values = points.map(p => p.position[axis]);
        return Math.max(...values) - Math.min(...values);
      }));
      const n = points.length;
      row.stats.textContent = n + (n === 1 ? " sprite" : " sprites") + " · " + row.track.duration.toFixed(2) +
        " s repeat · " + span.toFixed(2) + " block span";
    }
  }
  function tick(now) {
    if (!playing || !dialog.open) return;
    if (last) time.value = (time.valueAsNumber + (now - last) * 0.001 * Number($("compareSpeed").value)) % Number(time.max);
    last = now;
    draw();
    animation = requestAnimationFrame(tick);
  }
  function pause(stop) {
    cancelAnimationFrame(animation);
    playing = !stop;
    play.textContent = playing ? "Pause" : "Play";
    last = 0;
    if (playing) animation = requestAnimationFrame(tick);
  }
  function showTextures(on) {
    grid.classList.toggle("textures", on);
    textures.setAttribute("aria-pressed", on);
    for (const control of [time, play, $("compareReplay"), $("compareAngle"), $("compareSpeed")]) control.disabled = on;
    if (on) pause(true);
    else draw();
  }
  time.oninput = () => { pause(true); draw(); };
  $("compareAngle").onchange = draw;
  play.onclick = () => pause(playing);
  $("compareReplay").onclick = () => { time.value = 0; draw(); pause(false); };
  textures.onclick = () => showTextures(!grid.classList.contains("textures"));
  $("compareClose").onclick = () => dialog.close();
  addEventListener("resize", draw);
  dialog.onclose = () => {
    generation++;
    pause(true);
    grid.replaceChildren();
    rows = [];
  };
  function row(entry, track) {
    const section = document.createElement("section"), heading = document.createElement("h3");
    const stats = document.createElement("p"), screen = document.createElement("canvas");
    const strip = document.createElement("div");
    heading.textContent = title(entry);
    screen.setAttribute("aria-label", title(entry));
    for (const layer of [entry, ...(entry.children || [])]) {
      const img = document.createElement("img"), info = document.createElement("p");
      img.src = layer.texture;
      img.alt = layer.name + " texture";
      info.textContent = layer.name + " · " + layer.image.width + "×" + layer.image.height;
      strip.append(img, info);
    }
    section.append(heading, screen, stats, strip);
    grid.append(section);
    return { track, stats, canvas:screen };
  }
  open.onclick = async () => {
    const current = ++generation, list = Array.from(selected);
    dialog.showModal();
    status.textContent = "Loading effects…";
    $("compareControls").hidden = true;
    try {
      paint ??= Stage.create(canvas, true);
      if (!paint) throw Error("Comparison needs WebGL.");
      const tracks = await Promise.all(list.map(e => Preview.timeline(e)));
      if (!dialog.open || generation !== current) return;
      const duration = Preview.synchronize(tracks);
      time.max = duration;
      time.value = reducedMotion ? Math.min(...tracks.map(t => t.duration)) * 0.3 : 0;
      rows = tracks.map((t, i) => row(list[i], t));
      $("compareControls").hidden = false;
      status.textContent = "Shared time and scale · Seed 42 · Span measures the widest gap between sprite centers along one axis.";
      showTextures(false);
      pause(reducedMotion);
    } catch (error) {
      status.textContent = "Could not start comparison. " + error.message;
    }
  };
}
