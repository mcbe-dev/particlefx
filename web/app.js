{
  const TEXT = {
    en: {
      language: "한국어", groups: "Groups", search: "Search particles", none: "No matches", close: "close",
      all: "all", good: "good effects", bad: "bad effects", library: "library",
      play: "play", pause: "pause", shuffle: "random", reset: "reset", previous: "Previous particle", next: "Next particle",
      motion: "motion", colors: "colors", view: "view", files: "files",
      size: "size", amount: "amount", life: "lifetime", speed: "speed", spread: "spread", lift: "lift", every: "repeat",
      hue: "hue", saturation: "saturation", light: "brightness", tint: "tint",
      pace: "speed", scenery: "backdrop", dusk: "dusk", day: "day", night: "night", cave: "cave", white: "white", body: "player", on: "on", off: "off", zoom: "zoom",
      identifier: "name", command: "command", texture: "texture", copy: "copy", save: "download", copied: "copied", blocked: "blocked",
    },
    ko: {
      language: "english", groups: "분류", search: "파티클 검색", none: "검색 결과 없음", close: "닫기",
      all: "전체", good: "이로운 효과", bad: "해로운 효과", library: "기본",
      play: "재생", pause: "멈춤", shuffle: "무작위", reset: "초기화", previous: "이전 파티클", next: "다음 파티클",
      motion: "움직임", colors: "색", view: "보기", files: "파일",
      size: "크기", amount: "양", life: "수명", speed: "속도", spread: "퍼짐", lift: "떠오름", every: "반복",
      hue: "색상", saturation: "채도", light: "밝기", tint: "덧입힘",
      pace: "속도", scenery: "배경", dusk: "기본", day: "낮", night: "밤", cave: "동굴", white: "흰색", body: "플레이어", on: "켬", off: "끔", zoom: "확대",
      identifier: "이름", command: "명령어", texture: "텍스처", copy: "복사", save: "내려받기", copied: "복사됨", blocked: "복사 안 됨",
    },
  };
  const KOREAN = {
    blast: "폭발", crit: "치명타", curse_skull: "저주 해골", feathers: "깃털", flame: "불꽃", frost_nova: "서리 폭발", healing: "치유",
    heart: "하트", heartbreak: "깨진 하트", mana_gather: "마나 모으기", petals: "꽃잎", poison_cloud: "독구름", smoke: "연기", soul: "영혼",
    spell: "주문", star_twinkle: "반짝이는 별", void_flame: "공허의 불꽃", whirlwind: "회오리바람",
    effect_speed: "속도", effect_slowness: "속도 감소", effect_haste: "성급함", effect_mining_fatigue: "채굴 피로", effect_strength: "힘",
    effect_instant_health: "즉시 치유", effect_instant_damage: "즉시 피해", effect_jump_boost: "점프 강화", effect_nausea: "멀미",
    effect_regeneration: "재생", effect_resistance: "저항", effect_fire_resistance: "화염 저항", effect_water_breathing: "수중 호흡",
    effect_invisibility: "투명", effect_blindness: "실명", effect_night_vision: "야간 투시", effect_hunger: "허기", effect_weakness: "나약함",
    effect_poison: "독", effect_fatal_poison: "치명적인 독", effect_wither: "시듦", effect_health_boost: "생명력 강화", effect_absorption: "흡수",
    effect_saturation: "포화", effect_levitation: "공중 부양", effect_slow_falling: "느린 낙하", effect_conduit_power: "전달체의 힘",
    effect_breath_of_the_nautilus: "앵무조개의 숨결", effect_bad_omen: "흉조", effect_raid_omen: "습격 징조", effect_trial_omen: "시련 징조",
    effect_village_hero: "마을의 영웅", effect_darkness: "어둠", effect_wind_charged: "돌풍", effect_weaving: "방적", effect_oozing: "점액화",
    effect_infested: "벌레 먹음", effect_freezing: "빙결",
  };
  const GOOD = "speed haste strength instant_health jump_boost regeneration resistance fire_resistance water_breathing invisibility night_vision health_boost absorption saturation slow_falling conduit_power breath_of_the_nautilus village_hero".split(" ");
  const GROUPS = ["good", "bad", "library"], TABS = ["motion", "colors", "view", "files"];
  const MOTION = [["size", 0.25, 3, 0.05, 1], ["amount", 0.25, 4, 0.25, 1], ["life", 0.25, 3, 0.05, 1], ["speed", 0.25, 3, 0.05, 1],
    ["spread", 0, 3, 0.05, 1], ["lift", -4, 4, 0.1, 0], ["every", 0.1, 6, 0.1, null]];
  const SHADES = [["hue", -180, 180, 5, 0], ["saturation", 0, 2, 0.05, 1], ["light", 0.4, 1.6, 0.05, 1]];
  const ZOOM = ["zoom", 0.5, 3, 0.1, 1];
  const RANGES = new Map([...MOTION, ...SHADES, ZOOM].map((range) => [range[0], range]));
  const UNITS = { every: "s", hue: "", lift: "" };
  const SCENES = { dusk: ["#3b3f52", "#2b2e3d"], day: ["#8fc0f2", "#6fa03c"], night: ["#141a33", "#22301f"], cave: ["#26262a", "#3a3a3e"], white: ["#ffffff", "#e4e4e4"] };
  const BODY = [[-0.225, 1.35, 0.45, 0.45, "#a9a3ad"], [-0.225, 0.675, 0.45, 0.675, "#8b8590"], [-0.45, 0.675, 0.225, 0.675, "#99939e"],
    [0.225, 0.675, 0.225, 0.675, "#7b7580"], [-0.225, 0, 0.225, 0.675, "#77717c"], [0, 0, 0.225, 0.675, "#68626d"]];
  const VALID = /^[a-z0-9_.-]+:[a-z0-9_.-]+$/;
  const $ = (id) => document.getElementById(id);
  const hex = (r, g, b) => `#${[r, g, b].map((c) => Math.round(c).toString(16).padStart(2, "0")).join("")}`;
  const numbers = (code) => [1, 3, 5].map((i) => parseInt(code.slice(i, i + 2), 16));
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const title = (item) => (language === "ko" && KOREAN[item.name]) || item.name.replace("effect_", "").replaceAll("_", " ").replace(/^./, (c) => c.toUpperCase());
  const groupOf = (name) => (!name.startsWith("effect_") ? "library" : GOOD.includes(name.slice(7)) ? "good" : "bad");
  const slug = (name) => name.replaceAll("_", "-");
  const t = (key) => TEXT[language][key];

  const look = { pace: 1, scenery: "dusk", body: null, zoom: 1 };
  let language = navigator.language.startsWith("ko") ? "ko" : "en";
  let group = "all", tab = "motion", identifier, item, settings, usual, colors, tuned, texture, scene, playing = !calm, owed = 0, last = 0;

  function toHsl(r, g, b) {
    [r, g, b] = [r / 255, g / 255, b / 255];
    const top = Math.max(r, g, b), low = Math.min(r, g, b), l = (top + low) / 2, d = top - low;
    if (!d) return [0, 0, l];
    const h = top === r ? ((g - b) / d + 6) % 6 : top === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return [h * 60, d / (1 - Math.abs(2 * l - 1)), l];
  }
  function fromHsl(h, s, l) {
    const a = s * Math.min(l, 1 - l);
    return [0, 8, 4].map((n) => {
      const k = (n + h / 30) % 12;
      return 255 * (l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)));
    });
  }
  function shade(code) {
    if (settings.hue === 0 && settings.saturation === 1 && settings.light === 1) return code;
    const [h, s, l] = toHsl(...numbers(code));
    return hex(...fromHsl((h + settings.hue + 360) % 360, Math.min(1, s * settings.saturation), Math.min(1, l * settings.light)));
  }

  function sheetOf(entry, recolor) {
    const canvas = document.createElement("canvas"), context = canvas.getContext("2d", { willReadFrequently: true });
    canvas.width = entry.image.width;
    canvas.height = entry.image.height;
    context.drawImage(entry.image, 0, 0);
    if (recolor) {
      const pixels = context.getImageData(0, 0, canvas.width, canvas.height), { data } = pixels;
      for (let i = 0; i < data.length; i += 4) {
        if (!data[i + 3]) continue;
        [data[i], data[i + 1], data[i + 2]] = numbers(recolor(hex(data[i], data[i + 1], data[i + 2])));
      }
      context.putImageData(pixels, 0, 0);
    }
    return { canvas, tinted: new Map() };
  }
  function paletteOf(entry) {
    const { canvas } = sheetOf(entry), { data } = canvas.getContext("2d").getImageData(0, 0, canvas.width, canvas.height), found = new Map();
    for (let i = 0; i < data.length; i += 4) {
      if (data[i + 3]) {
        const code = hex(data[i], data[i + 1], data[i + 2]);
        found.set(code, (found.get(code) || 0) + 1);
      }
    }
    return [...found].sort((a, b) => b[1] - a[1]).slice(0, 12).map(([code]) => code);
  }

  function sprite(sheet, particle, file) {
    const effect = file.particle_effect, uv = effect.components["minecraft:particle_appearance_billboard"].uv;
    const material = effect.description.basic_render_parameters.material;
    const alpha = material === "particles_alpha" ? 1 : particle.color[3], tone = particle.color.slice(0, 3).map((c) => Math.round(c * 32) / 32);
    const [u, v, w, h] = particle.rect, sx = sheet.canvas.width / (uv.texture_width || 1), sy = sheet.canvas.height / (uv.texture_height || 1);
    const rect = [u * sx, v * sy, w * sx, h * sy].map(Math.round);
    if (tone.every((c) => c === 1)) return [sheet.canvas, rect, alpha, material];
    const key = `${rect}|${tone}`;
    if (!sheet.tinted.has(key)) {
      const small = document.createElement("canvas"), context = small.getContext("2d");
      [small.width, small.height] = [rect[2], rect[3]];
      context.drawImage(sheet.canvas, ...rect, 0, 0, rect[2], rect[3]);
      const pixels = context.getImageData(0, 0, rect[2], rect[3]);
      for (let i = 0; i < pixels.data.length; i += 1) if (i % 4 < 3) pixels.data[i] *= tone[i % 4];
      context.putImageData(pixels, 0, 0);
      if (sheet.tinted.size > 600) sheet.tinted.clear();
      sheet.tinted.set(key, small);
    }
    return [sheet.tinted.get(key), [0, 0, rect[2], rect[3]], alpha, material];
  }

  function draw(canvas, shown, sheet, file, { scenery = "dusk", body = false, zoom = 1 } = {}) {
    const ratio = Math.min(2, devicePixelRatio || 1), width = Math.round(canvas.clientWidth * ratio), height = Math.round(canvas.clientHeight * ratio);
    if (!width || !height) return;
    if (canvas.width !== width || canvas.height !== height) [canvas.width, canvas.height] = [width, height];
    const context = canvas.getContext("2d"), { preview } = shown, [sky, floor] = SCENES[scenery];
    const scale = Math.min(width / preview.width, height / preview.height) * zoom, ground = Math.round(height * 0.86);
    context.fillStyle = sky;
    context.fillRect(0, 0, width, ground);
    context.fillStyle = floor;
    context.fillRect(0, ground, width, height - ground);
    context.imageSmoothingEnabled = false;
    const figure = () => {
      for (const [x, y, w, h, color] of BODY) {
        context.fillStyle = color;
        context.fillRect(Math.round(width / 2 + x * scale), Math.round(ground - (y + h) * scale), Math.ceil(w * scale), Math.ceil(h * scale));
      }
    };
    let standing = body;
    for (const particle of [...shown.particles].sort((a, b) => a.position[2] - b.position[2])) {
      if (standing && particle.position[2] >= 0) {
        figure();
        standing = false;
      }
      const [source, rect, alpha, material] = sprite(sheet, particle, file), w = 2 * particle.size[0] * scale, h = 2 * particle.size[1] * scale;
      if (w < 0.5 || h < 0.5) continue;
      context.save();
      context.translate(Math.round(width / 2 + particle.position[0] * scale), Math.round(ground - (preview.floor + particle.position[1]) * scale));
      if (particle.rotation) context.rotate((-particle.rotation * Math.PI) / 180);
      context.globalAlpha = alpha;
      if (material === "particles_add") context.globalCompositeOperation = "lighter";
      context.drawImage(source, ...rect, Math.round(-w / 2), Math.round(-h / 2), Math.round(w), Math.round(h));
      context.restore();
    }
    if (standing) figure();
  }

  const warm = (shown, seconds) => {
    for (let i = 0; i < seconds / Engine.TICK; i++) shown.step();
    return shown;
  };
  const parts = () => item.particle.particle_effect.components;
  const wearing = () => look.body ?? groupOf(item.name) !== "library";

  function name() {
    const id = VALID.test(identifier) ? identifier : item.particle.particle_effect.description.identifier, [space, short] = id.split(":");
    tuned.particle_effect.description.identifier = id;
    tuned.particle_effect.description.basic_render_parameters.texture = `textures/particle/${space}/${short}`;
  }
  function rebuild() {
    tuned = Engine.tune(item.particle, settings);
    name();
    texture = sheetOf(item, (code) => colors.get(code) || shade(code));
    scene = warm(new Engine.Scene(tuned, { ...item.preview, every: settings.every }), 0.5);
  }
  function fresh() {
    usual = Object.fromEntries([...MOTION, ...SHADES].map(([key, , , , base]) => [key, base]));
    usual.every = Math.round((item.preview.every || item.seconds) * 10) / 10;
    settings = { ...usual, tint: null };
    colors = new Map();
  }

  const valueOf = (key) => (key === "zoom" ? look.zoom : settings[key]);
  const baseOf = (key) => (key === "zoom" ? 1 : usual[key]);
  const shownValue = (key) => `${valueOf(key)}${UNITS[key] ?? "x"}`;
  const filled = (key) => {
    const [, min, max] = RANGES.get(key);
    return `${((valueOf(key) - min) / (max - min)) * 100}%`;
  };
  const range = (key) => {
    const [, min, max, step] = RANGES.get(key);
    return `<input type="range" id="${key}" min="${min}" max="${max}" step="${step}" value="${valueOf(key)}" style="--at:${filled(key)}">`;
  };
  const slider = (key) => `<div class="slider${valueOf(key) === baseOf(key) ? "" : " changed"}"><label for="${key}">${t(key)}</label><button type="button" data-undo="${key}" aria-label="${t(key)} ${t("reset")}">${shownValue(key)}</button>${range(key)}</div>`;
  const choices = (key, options) => `<div class="field"><span>${t(key)}</span><div role="group" aria-label="${t(key)}">${options.map(([value, text, on]) => `<button type="button" data-look="${key}" data-value="${value}" aria-pressed="${on}">${text}</button>`).join("")}</div></div>`;
  const files = (key, actions) => `<div class="field"><span>${t(key) || key}</span><div>${actions.map(([action, text]) => `<button type="button" data-action="${action}">${t(text)}</button>`).join("")}</div></div>`;
  function swatches() {
    return item.palette.map((code) => `<input type="color" data-color="${code}" value="${colors.get(code) || shade(code)}" aria-label="${code}">`).join("");
  }
  const PANELS = {
    motion() {
      const fixed = { amount: parts()["minecraft:emitter_rate_manual"], lift: parts()["minecraft:particle_motion_parametric"]?.relative_position };
      return `<div class="pair">${MOTION.filter(([key]) => !fixed[key]).map(([key]) => slider(key)).join("")}</div>`;
    },
    colors() {
      const tint = parts()["minecraft:particle_appearance_tinting"] ? `<div class="slider"><label for="tint">${t("tint")}</label><input type="color" id="tint" value="${settings.tint || "#ffffff"}"></div>` : "";
      return `<div class="pair">${SHADES.map(([key]) => slider(key)).join("")}${tint}</div><div class="swatches" id="swatches">${swatches()}</div>`;
    },
    view() {
      return choices("pace", [0.25, 0.5, 1, 2].map((pace) => [pace, `${pace}x`, pace === look.pace]))
        + choices("scenery", Object.keys(SCENES).map((key) => [key, t(key), key === look.scenery]))
        + choices("body", [["on", t("on"), wearing()], ["off", t("off"), !wearing()]])
        + `<div class="field"><label for="zoom">${t("zoom")}</label>${range("zoom")}</div>`;
    },
    files() {
      return `<div class="field"><label for="identifier">${t("identifier")}</label><input type="text" id="identifier" value="${identifier}" spellcheck="false" autocapitalize="none" autocomplete="off" aria-invalid="${!VALID.test(identifier)}"></div>`
        + files("json", [["copyjson", "copy"], ["savejson", "save"]]) + files("command", [["copycommand", "copy"]]) + files("texture", [["savepng", "save"]]);
    },
  };
  function panel() {
    $("panel").innerHTML = PANELS[tab]();
  }
  function head() {
    const list = visible(), at = list.indexOf(item);
    $("name").textContent = title(item);
    $("place").textContent = at < 0 ? "" : `${at + 1}/${list.length}`;
    $("tabs").innerHTML = TABS.map((key) => `<button type="button" role="tab" data-tab="${key}" aria-selected="${key === tab}" tabindex="${key === tab ? 0 : -1}">${t(key)}</button>`).join("");
    $("play").textContent = t(playing ? "pause" : "play");
  }

  const visible = () => PARTICLES.filter((entry) => !entry.card.hidden);
  function select(entry) {
    item = entry;
    identifier = item.particle.particle_effect.description.identifier;
    fresh();
    rebuild();
    head();
    panel();
    if (!$("sheet").open) $("sheet").showModal();
  }
  function open(entry) {
    history.pushState({ opened: true }, "", `#${slug(entry.name)}`);
    select(entry);
  }
  function step(by) {
    const list = visible().includes(item) ? visible() : PARTICLES, entry = list[(list.indexOf(item) + by + list.length) % list.length];
    history.replaceState(history.state, "", `#${slug(entry.name)}`);
    select(entry);
  }
  function close() {
    if (history.state?.opened) return history.back();
    history.replaceState(null, "", location.pathname + location.search);
    follow();
  }
  function follow() {
    const wanted = PARTICLES.find((entry) => slug(entry.name) === location.hash.slice(1));
    if (wanted) return select(wanted);
    if (!$("sheet").open) return;
    $("sheet").close();
    item.card.scrollIntoView({ block: "nearest" });
    item.card.focus({ preventScroll: true });
  }

  function filter() {
    const query = $("search").value.trim().toLowerCase();
    for (const entry of PARTICLES) {
      const names = `${entry.name.replaceAll("_", " ")} ${entry.name} ${KOREAN[entry.name] || ""} ${entry.about}`.toLowerCase();
      entry.card.hidden = (group !== "all" && groupOf(entry.name) !== group) || !names.includes(query);
    }
    for (const section of $("shelf").children) section.hidden = !section.querySelector(".tile:not([hidden])");
    $("none").hidden = visible().length > 0;
  }
  function translate() {
    document.documentElement.lang = language;
    for (const node of document.querySelectorAll("[data-t]")) node.textContent = t(node.dataset.t);
    for (const node of document.querySelectorAll("[data-label]")) node.setAttribute("aria-label", t(node.dataset.label));
    $("language").textContent = t("language");
    $("groups").innerHTML = ["all", ...GROUPS].map((key) => `<button type="button" data-group="${key}" aria-pressed="${key === group}">${t(key)}<span>${PARTICLES.filter(({ name }) => key === "all" || groupOf(name) === key).length}</span></button>`).join("");
    for (const section of $("shelf").children) section.firstChild.textContent = `${t(section.dataset.group)}.`;
    for (const entry of PARTICLES) entry.card.lastChild.textContent = title(entry);
  }

  function say(button, key) {
    const text = button.textContent;
    if (button.dataset.busy) return;
    button.dataset.busy = "1";
    button.textContent = t(key);
    setTimeout(() => {
      button.textContent = text;
      delete button.dataset.busy;
    }, 1200);
  }
  const copy = (text, button) => navigator.clipboard.writeText(text).then(() => say(button, "copied"), () => say(button, "blocked"));
  function save(url, extension) {
    const link = document.createElement("a");
    link.href = url;
    link.download = `${tuned.particle_effect.description.identifier.split(":")[1]}.${extension}`;
    link.click();
  }
  const json = () => `${JSON.stringify(tuned, null, 2)}\n`;
  const ACTIONS = {
    copyjson: (button) => copy(json(), button),
    copycommand: (button) => copy(`/particle ${tuned.particle_effect.description.identifier} ~ ~1 ~`, button),
    savejson() {
      const url = URL.createObjectURL(new Blob([json()], { type: "application/json" }));
      save(url, "json");
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    },
    savepng: () => save(texture.canvas.toDataURL(), "png"),
  };

  function slide(input) {
    const key = input.id;
    if (key === "zoom") look.zoom = +input.value;
    else settings[key] = +input.value;
    input.style.setProperty("--at", filled(key));
    const row = input.closest(".slider");
    if (row) {
      row.classList.toggle("changed", valueOf(key) !== baseOf(key));
      row.querySelector("button").textContent = shownValue(key);
    }
    if (key === "zoom") return;
    if ($("swatches")) $("swatches").innerHTML = swatches();
    rebuild();
  }
  function toggle() {
    playing = !playing;
    head();
  }
  function shuffle() {
    const between = (low, high) => low + (high - low) * Math.random();
    fresh();
    for (const [key, low, high] of [["size", 0.7, 1.6], ["amount", 0.5, 2.5], ["life", 0.7, 1.6], ["speed", 0.6, 1.8], ["spread", 0.6, 1.6]]) {
      settings[key] = Math.round(between(low, high) * 20) / 20;
    }
    if (parts()["minecraft:emitter_rate_manual"]) settings.amount = 1;
    settings.hue = Math.round(between(-180, 180) / 5) * 5;
    if (parts()["minecraft:particle_appearance_tinting"]) settings.tint = hex(...fromHsl(between(0, 360), 0.8, 0.65));
    rebuild();
    panel();
  }
  function swipe() {
    let from = null;
    $("stage").addEventListener("pointerdown", (event) => { from = event.target.id === "close" ? null : [event.clientX, event.clientY]; });
    $("stage").addEventListener("pointercancel", () => { from = null; });
    $("stage").addEventListener("pointerup", (event) => {
      if (!from) return;
      const x = event.clientX - from[0], y = event.clientY - from[1];
      from = null;
      if (Math.abs(x) > 40 && Math.abs(x) > 1.5 * Math.abs(y)) step(x < 0 ? 1 : -1);
      else if (Math.hypot(x, y) < 8) toggle();
    });
  }
  function turn(to) {
    tab = to;
    head();
    panel();
    $("panel").scrollTop = 0;
  }

  function bind() {
    $("panel").addEventListener("input", ({ target }) => {
      if (target.type === "range") return slide(target);
      if (target.id === "identifier") {
        identifier = target.value.trim().toLowerCase();
        target.setAttribute("aria-invalid", !VALID.test(identifier));
        return name();
      }
      if (target.id === "tint") settings.tint = target.value;
      else colors.set(target.dataset.color, target.value);
      rebuild();
    });
    $("panel").addEventListener("click", ({ target }) => {
      const { undo, look: key, value, action } = target.dataset;
      if (undo) {
        $(undo).value = baseOf(undo);
        slide($(undo));
      } else if (key) {
        look[key] = key === "pace" ? +value : key === "body" ? value === "on" : value;
        panel();
        $("panel").querySelector(`[data-look="${key}"][data-value="${value}"]`).focus({ preventScroll: true });
      } else if (action) ACTIONS[action](target);
    });
    $("tabs").addEventListener("click", ({ target }) => { if (target.dataset.tab) turn(target.dataset.tab); });
    $("tabs").addEventListener("keydown", (event) => {
      const by = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
      if (!by) return;
      event.stopPropagation();
      turn(TABS[(TABS.indexOf(tab) + by + TABS.length) % TABS.length]);
      $("tabs").querySelector("[aria-selected=true]").focus();
    });
    $("sheet").addEventListener("keydown", (event) => {
      if (event.target.tagName === "INPUT") return;
      if (event.key === "ArrowLeft") step(-1);
      if (event.key === "ArrowRight") step(1);
    });
    $("sheet").addEventListener("cancel", (event) => {
      event.preventDefault();
      close();
    });
    $("close").onclick = close;
    $("previous").onclick = () => step(-1);
    $("next").onclick = () => step(1);
    $("play").onclick = toggle;
    $("shuffle").onclick = shuffle;
    $("reset").onclick = () => { fresh(); rebuild(); panel(); };
    $("language").onclick = () => { language = language === "ko" ? "en" : "ko"; translate(); };
    $("search").addEventListener("input", filter);
    $("search").addEventListener("keydown", (event) => { if (event.key === "Enter") event.target.blur(); });
    $("groups").onclick = ({ target }) => {
      const button = target.closest("button");
      if (!button) return;
      group = button.dataset.group;
      for (const chip of $("groups").children) chip.setAttribute("aria-pressed", chip === button);
      button.scrollIntoView({ block: "nearest", inline: "center" });
      filter();
      const bar = document.querySelector(".bar");
      if (bar.getBoundingClientRect().top <= 0) scrollTo(0, $("shelf").offsetTop - bar.offsetHeight);
    };
    addEventListener("popstate", follow);
    swipe();
  }

  function frame(now) {
    const passed = Math.min(0.1, (now - last) / 1000);
    last = now;
    requestAnimationFrame(frame);
    if ($("sheet").open) {
      owed += playing ? passed * look.pace : 0;
      for (; owed >= Engine.TICK; owed -= Engine.TICK) scene.step();
      draw($("view"), scene, texture, tuned, { ...look, body: wearing() });
      return;
    }
    for (const entry of PARTICLES) {
      if (!entry.near) continue;
      entry.owed += calm ? 0 : passed;
      if (entry.owed < Engine.TICK && entry.drawn) continue;
      for (; entry.owed >= Engine.TICK; entry.owed -= Engine.TICK) entry.scene.step();
      draw(entry.card.firstChild, entry.scene, entry.sheet, entry.particle, { zoom: groupOf(entry.name) === "library" ? 1 : 1.1 });
      entry.drawn = true;
    }
  }

  function shelve(entry, watcher) {
    entry.palette = paletteOf(entry);
    entry.sheet = sheetOf(entry);
    entry.scene = warm(new Engine.Scene(entry.particle, entry.preview), 0.7);
    entry.owed = 0;
    entry.card = document.createElement("button");
    entry.card.type = "button";
    entry.card.className = "tile";
    entry.card.append(document.createElement("canvas"), document.createElement("span"));
    entry.card.onclick = () => open(entry);
    watcher.observe(entry.card);
    return entry.card;
  }
  async function start() {
    const watcher = new IntersectionObserver((seen) => {
      for (const { target, isIntersecting } of seen) {
        const entry = PARTICLES.find(({ card }) => card === target);
        [entry.near, entry.drawn] = [isIntersecting, false];
      }
    }, { rootMargin: "100px" });
    await Promise.all(PARTICLES.map((entry) => {
      entry.image = new Image();
      entry.image.src = entry.texture;
      return entry.image.decode();
    }));
    PARTICLES.sort((a, b) => GROUPS.indexOf(groupOf(a.name)) - GROUPS.indexOf(groupOf(b.name)));
    for (const key of GROUPS) {
      const section = document.createElement("section"), grid = document.createElement("div");
      section.dataset.group = key;
      grid.className = "grid";
      grid.append(...PARTICLES.filter(({ name }) => groupOf(name) === key).map((entry) => shelve(entry, watcher)));
      section.append(document.createElement("h2"), grid);
      $("shelf").append(section);
    }
    translate();
    filter();
    bind();
    follow();
    requestAnimationFrame(frame);
  }
  start();
}
