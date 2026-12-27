// A private, in-memory workspace. Imported effects never join PARTICLES.
function setupEditor(keep, support) {
  const $ = id => document.getElementById(id);
  const dialog = $("editor"), input = $("editJSON"), picker = $("editPick"), status = $("editStatus");
  const save = $("editSave"), json = $("editDownload"), time = $("editTime");
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 480;
  let render, assets, original, edited, valid, originalError, generation = 0, animation, last, timer;
  const disable = () => { valid = null; save.disabled = json.disabled = true; };
  function stop() {
    cancelAnimationFrame(animation);
    animation = last = 0;
    $("editPlay").textContent = "Play";
  }
  function fail(error) {
    stop();
    disable();
    status.textContent = "Check input · " + error.message;
    status.dataset.error = "true";
  }
  function draw() {
    if (!edited) return;
    const t = time.valueAsNumber;
    $("editClock").value = t.toFixed(2) + " s";
    time.style.setProperty("--at", (100*t/time.max) + "%");
    for (const [track,id] of [[original,"editBefore"],[edited,"editAfter"]]) {
      if (!track) continue;
      try {
        track.seek(t).draw(render, $("editView").value);
        $(id).getContext("2d").drawImage(canvas,0,0);
      } catch (error) {
        if (id !== "editBefore") throw error;
        originalError = error.message;
        $("editBefore").width = 480;
      }
    }
  }
  function tick(now) {
    if (last) time.value = (time.valueAsNumber + Math.min((now-last)/1000,.1)) % Number(time.max);
    last = now;
    try { draw(); animation = requestAnimationFrame(tick); } catch (error) { fail(error); }
  }
  function warnings(entry) {
    const gaps = new Set();
    for (const layer of [entry,...entry.children]) {
      const fx = layer.particle.particle_effect;
      for (const name of Object.keys(fx.components))
        if (!support.components.includes(name.replace(/^minecraft:/,""))) gaps.add("Unsupported component " + name);
      for (const [,fn] of JSON.stringify(fx).toLowerCase().matchAll(/\bmath\.(\w+)/g))
        if (!support.math.includes(fn)) gaps.add("Unsupported math." + fn);
      for (const [,q] of JSON.stringify(fx).toLowerCase().matchAll(/\b(?:q|query)\.(\w+)/g))
        gaps.add("Check game context for query." + q);
    }
    return [...gaps].join(" · ");
  }
  async function refresh(version) {
    if (version !== generation || !dialog.open) return;
    try {
      const next = assets.source(picker.value, JSON.parse(input.value));
      const warning = warnings(next.entry);
      let a = original, beforeError = "";
      if (!a) {
        try { a = await Preview.timeline(assets.source(picker.value).entry); }
        catch (error) { beforeError = error.message; }
      }
      const b = await Preview.timeline(next.entry);
      if (version !== generation || !dialog.open) return;
      original = a;
      originalError = beforeError;
      edited = b;
      render ||= Stage.create(canvas, true);
      if (!render) throw Error("WebGL is unavailable.");
      draw();
      valid = next;
      status.dataset.error = String(!!warning || !!originalError);
      status.textContent = (originalError ? "Original unavailable · " + originalError + " · " : "") + (warning || "Rendered locally · " + next.bundle.size + " assets · Seed 42");
      save.disabled = json.disabled = false;
    } catch (e) { if (version === generation) fail(e); }
  }
  function choose() {
    stop();
    disable();
    original = edited = null;
    for (const id of ["editBefore","editAfter"]) $(id).width = 480;
    input.value = JSON.stringify(assets.docs.get(picker.value).file,null,2);
    time.value = 0.35;
    refresh(++generation);
  }
  async function load(files) {
    if (!files.length) return;
    const version = ++generation;
    stop();
    disable();
    status.textContent = "Reading local files…";
    try {
      const loaded = await LocalAssets.read(files);
      if (generation !== version || !dialog.open) return;
      assets = loaded;
      picker.replaceChildren(...[...assets.docs.keys()].map(id => new Option(id,id)));
      $("editBody").hidden = false;
      choose();
    } catch (e) { if (version === generation) fail(e); }
  }
  $("editorOpen").hidden = false;
  $("editorOpen").onclick = () => dialog.showModal();
  $("editorClose").onclick = () => dialog.close();
  dialog.onclose = () => {
    generation++;
    stop();
    disable();
    clearTimeout(timer);
    assets = original = edited = null;
    input.value = status.textContent = "";
    picker.replaceChildren();
    $("editBody").hidden = true;
    for (const id of ["editBefore","editAfter"]) $(id).width = 480;
  };
  $("editInput").onchange = e => { load([...e.target.files]); e.target.value = ""; };
  dialog.ondragover = event => event.preventDefault();
  dialog.ondrop = event => { event.preventDefault(); load([...event.dataTransfer.files]); };
  picker.onchange = choose;
  input.oninput = () => {
    stop();
    disable();
    clearTimeout(timer);
    const version = ++generation;
    timer = setTimeout(() => refresh(version),220);
  };
  $("editReset").onclick = choose;
  $("editView").onchange = time.oninput = () => {
    stop();
    try { draw(); } catch (error) { fail(error); }
  };
  $("editPlay").onclick = () => {
    if (animation) return stop();
    $("editPlay").textContent = "Pause";
    animation = requestAnimationFrame(tick);
  };
  save.onclick = () => { if (valid) keep(Pack.zip(valid.bundle),"zip","edited-assets"); };
  json.onclick = () => {
    if (valid) keep(new Blob([JSON.stringify(valid.entry.particle,null,2)],{type:"application/json"}),"json","edited-particle");
  };
}
