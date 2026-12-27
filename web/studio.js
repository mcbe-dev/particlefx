function createStudio(entries, title, keep) {
  const $ = id => document.getElementById(id);
  const catalog = new Map(entries.map(e => [e.name, e]));
  const dialog = $("studio"), time = $("sceneTime"), status = $("sceneStatus");
  let selectionKey, scene, clip, render, generation = 0, animation, last;

  function draw() {
    if (!clip) return;
    const t = time.valueAsNumber;
    const counts = clip.draw(render, t, $("sceneAngle").value);
    time.style.setProperty("--at", (100 * t / time.max) + "%");
    $("sceneClock").value = t.toFixed(2) + " s";
    $("sceneCount").value = counts.join(" + ") + " sprites";
  }
  function pause() {
    cancelAnimationFrame(animation);
    last = animation = null;
    $("scenePlay").textContent = "Play";
  }
  function tick(now) {
    if (last) time.value = (time.valueAsNumber + Math.min(now - last, 100) / 1000) % Number(time.max);
    last = now;
    draw();
    animation = requestAnimationFrame(tick);
  }
  async function update(value, rebuild = false) {
    const next = Composer.parse(value, catalog);
    const version = ++generation;
    const ready = await Composer.compile(next, catalog);
    if (generation !== version || !dialog.open) return;
    scene = next;
    clip = ready;
    time.max = clip.duration;
    if (rebuild) buildRows();
    const scripted = scene.layers.some(r => catalog.get(r.id).technical.script === "required");
    const offset = scene.layers.some(r => r.x || r.y || r.z);
    status.textContent = scripted ? "Script API required · linked motion uses demo targets."
      : offset ? "Use a script to place offset layers." : "Fixed origins · timed particle events are possible.";
    draw();
  }
  const report = e => { status.textContent = e.message; };
  function buildRows() {
    const rows = $("sceneRows");
    rows.replaceChildren();
    for (const [index, row] of scene.layers.entries()) {
      const group = document.createElement("fieldset"), legend = document.createElement("legend");
      legend.textContent = (index + 1) + " · " + title(catalog.get(row.id));
      group.append(legend);
      const input = (key, text, type) => {
        const label = document.createElement("label"), field = document.createElement("input");
        label.textContent = text;
        field.type = type;
        field.name = key;
        if (type === "number") {
          [field.min, field.max] = Composer.limits[key];
          field.step = "any";
          field.required = true;
        }
        field.value = row[key] ?? "#ffffff";
        field.onchange = () => {
          if (!field.reportValidity()) { field.value = scene.layers[index][key]; return; }
          const next = structuredClone(scene);
          next.layers[index][key] = type === "number" ? field.valueAsNumber : field.value;
          update(next).catch(report);
        };
        label.append(field);
        group.append(label);
      };
      for (const [key,text] of Object.entries({ start:"Start (s)", x:"X", y:"Y", z:"Z", size:"Size ×", life:"Life ×" }))
        input(key, text, "number");
      input("tint", "Tint", "color");
      const reset = document.createElement("button");
      reset.textContent = "Original tint";
      reset.onclick = () => {
        const next = structuredClone(scene);
        next.layers[index].tint = null;
        update(next,true).catch(report);
      };
      group.append(reset);
      rows.append(group);
    }
  }
  $("scenePlay").onclick = () => {
    if (animation) return pause();
    $("scenePlay").textContent = "Pause";
    animation = requestAnimationFrame(tick);
  };
  time.oninput = () => { pause(); draw(); };
  $("sceneAngle").onchange = draw;
  $("scenePack").onclick = () => {
    try {
      const namespace = $("namespace").value;
      const files = Pack.build(scene, catalog, namespace, TERMS.particleNotice, Composer, Engine, Rig);
      keep(Pack.zip(files), "mcpack", namespace);
      status.textContent = "Resource pack exported. See README.txt for commands and scripts.";
    } catch (error) { report(error); }
  };
  $("sceneSave").onclick = () => {
    if (scene) keep(new Blob([JSON.stringify(scene, null, 2)], {type:"application/json"}), "json", "particle-scene");
  };
  $("sceneLoad").onchange = async event => {
    const file = event.target.files[0];
    if (!file) return;
    event.target.value = "";
    try {
      if (file.size > 32768) throw Error("Scene exceeds 32 KB.");
      pause();
      await update(JSON.parse(await file.text()), true);
    } catch (e) { report(e); }
  };
  $("sceneClose").onclick = () => dialog.close();
  dialog.onclose = () => { pause(); generation++; };
  return selected => {
    dialog.showModal();
    render ||= Stage.create($("sceneCanvas"), true);
    if (!render) { status.textContent = "WebGL is unavailable."; return; }
    time.value = 0.3;
    const key = selected.map(e => e.name).join(",");
    if (scene && (key === selectionKey || !key)) { draw(); return; }
    selectionKey = key;
    update({ format:Composer.format, layers:(selected.length ? selected : [entries[0]]).map(e => Composer.layer(e.name)) }, true).catch(report);
  };
}
