{
  const TEXT = {
    en: {
      lead: "Pick a Minecraft Bedrock particle, change it, and take the files.", language: "한국어", restart: "Restart", play: "Play", stop: "Pause",
      pace: "Playback speed", scenery: "Background", split: "Light and dark", day: "Day", night: "Night", cave: "Cave", white: "White", body: "Player",
      motion: "Shape and motion", colors: "Colors", tint: "Tint over the sprite", shuffle: "Surprise me", reset: "Reset", take: "Take it",
      identifier: "Identifier", copyjson: "Copy JSON", copycommand: "Copy command", savejson: "Download JSON", savepng: "Download texture",
      search: "Search particles", none: "No particle matches.", copied: "Copied.", blocked: "The browser blocked copying.",
      all: "All", library: "Library", good: "Good effects", bad: "Bad effects",
      size: "Size", life: "Lifetime", speed: "Motion speed", amount: "Amount", spread: "Spread", lift: "Lift", every: "Repeat every", zoom: "Zoom",
      hue: "Hue", saturation: "Saturation", light: "Brightness", badid: "Use the form namespace:name with lowercase letters, digits and _.",
    },
    ko: {
      lead: "마인크래프트 베드락 파티클을 골라 바꿔 보고, 파일로 가져가세요.", language: "English", restart: "다시 재생", play: "재생", stop: "일시정지",
      pace: "재생 속도", scenery: "배경", split: "밝음과 어두움", day: "낮", night: "밤", cave: "동굴", white: "흰색", body: "플레이어",
      motion: "모양과 움직임", colors: "색", tint: "그림 위에 입히는 색", shuffle: "무작위로 바꾸기", reset: "초기화", take: "가져가기",
      identifier: "식별자", copyjson: "JSON 복사", copycommand: "명령어 복사", savejson: "JSON 내려받기", savepng: "텍스처 내려받기",
      search: "파티클 검색", none: "맞는 파티클이 없습니다.", copied: "복사했습니다.", blocked: "브라우저가 복사를 막았습니다.",
      all: "전체", library: "라이브러리", good: "이로운 효과", bad: "해로운 효과",
      size: "크기", life: "수명", speed: "움직임 속도", amount: "양", spread: "퍼짐", lift: "떠오르는 힘", every: "반복 간격", zoom: "확대",
      hue: "색상", saturation: "채도", light: "밝기", badid: "namespace:name 형식으로, 영문 소문자와 숫자, _만 쓸 수 있습니다.",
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
  const SLIDERS = [["size", 0.25, 3, 0.05, 1], ["amount", 0.25, 4, 0.25, 1], ["life", 0.25, 3, 0.05, 1], ["speed", 0.25, 3, 0.05, 1],
    ["spread", 0, 3, 0.05, 1], ["lift", -4, 4, 0.1, 0], ["every", 0.1, 6, 0.1, null], ["zoom", 0.5, 3, 0.1, 1]];
  const SHADES = [["hue", -180, 180, 5, 0], ["saturation", 0, 2, 0.05, 1], ["light", 0.4, 1.6, 0.05, 1]];
  const SCENES = { day: ["#8fc0f2", "#6fa03c"], night: ["#141a33", "#22301f"], cave: ["#26262a", "#3a3a3e"], white: ["#ffffff", "#e4e4e4"] };
  const LEFT = ["#688098", "#4e623e"], RIGHT = ["#343c48", "#283024"];
  const BODY = [[-0.225, 1.35, 0.45, 0.45, "#a9a3ad"], [-0.225, 0.675, 0.45, 0.675, "#8b8590"], [-0.45, 0.675, 0.225, 0.675, "#99939e"],
    [0.225, 0.675, 0.225, 0.675, "#7b7580"], [-0.225, 0, 0.225, 0.675, "#77717c"], [0, 0, 0.225, 0.675, "#68626d"]];
  const $ = (id) => document.getElementById(id);
  const hex = (r, g, b) => `#${[r, g, b].map((c) => Math.round(c).toString(16).padStart(2, "0")).join("")}`;
  const numbers = (code) => [1, 3, 5].map((i) => parseInt(code.slice(i, i + 2), 16));
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const title = (item) => (language === "ko" && KOREAN[item.name]) || item.name.replace("effect_", "").replaceAll("_", " ").replace(/^./, (c) => c.toUpperCase());
  const groupOf = (name) => (!name.startsWith("effect_") ? "library" : GOOD.includes(name.slice(7)) ? "good" : "bad");
  const t = (key) => TEXT[language][key];

  let language = navigator.language.startsWith("ko") ? "ko" : "en";
  let group = "all", item, settings, colors, tuned, texture, scene, playing = !calm, owed = 0, last = 0;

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

  function draw(canvas, shown, sheet, file, { scenery, body, zoom = 1 }) {
    const context = canvas.getContext("2d"), { width, height } = canvas, { preview } = shown;
    const scale = Math.min(width / preview.width, height / preview.height) * zoom, ground = Math.round(height * 0.82);
    const backdrop = ([sky, floor], x, w) => {
      context.fillStyle = sky;
      context.fillRect(x, 0, w, ground);
      context.fillStyle = floor;
      context.fillRect(x, ground, w, height - ground);
    };
    if (scenery === "split") {
      backdrop(LEFT, 0, width / 2);
      backdrop(RIGHT, width / 2, width / 2);
    } else backdrop(SCENES[scenery], 0, width);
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

  function rebuild() {
    tuned = Engine.tune(item.particle, settings);
    const id = $("identifier").value.trim().toLowerCase(), valid = /^[a-z0-9_.-]+:[a-z0-9_.-]+$/.test(id);
    const [space, name] = (valid ? id : item.particle.particle_effect.description.identifier).split(":");
    tuned.particle_effect.description.identifier = `${space}:${name}`;
    tuned.particle_effect.description.basic_render_parameters.texture = `textures/particle/${space}/${name}`;
    $("note").textContent = valid ? "" : t("badid");
    texture = sheetOf(item, (code) => colors.get(code) || shade(code));
    $("sheet").src = texture.canvas.toDataURL();
    const wide = texture.canvas.width, tall = texture.canvas.height;
    $("sheet").style.height = `${Math.min(320, tall * 4)}px`;
    $("sheet").style.width = `${(Math.min(320, tall * 4) * wide) / tall}px`;
    scene = warm(new Engine.Scene(tuned, { ...item.preview, every: settings.every }), calm ? 0.7 : 0);
  }

  function slider([key, min, max, step]) {
    const off = (key === "amount" && item.particle.particle_effect.components["minecraft:emitter_rate_manual"]) ||
      (key === "lift" && item.particle.particle_effect.components["minecraft:particle_motion_parametric"]?.relative_position);
    const unit = key === "every" ? " s" : key === "hue" || key === "lift" ? "" : "x";
    return `<label class="slider${off ? " off" : ""}"><span>${t(key)}<output id="${key}-out">${settings[key]}${unit}</output></span><input type="range" id="${key}" min="${min}" max="${max}" step="${step}" value="${settings[key]}" data-unit="${unit}"${off ? " disabled" : ""}></label>`;
  }
  function swatches() {
    $("palette").innerHTML = item.palette.map((code) => `<input type="color" id="color-${code.slice(1)}" value="${colors.get(code) || shade(code)}" aria-label="${code}" title="${code}">`).join("");
  }
  function panel() {
    $("name").textContent = title(item);
    $("about").textContent = language === "en" ? item.about : "";
    $("sliders").innerHTML = SLIDERS.map(slider).join("");
    $("shades").innerHTML = SHADES.map(slider).join("");
    $("tintrow").hidden = !item.particle.particle_effect.components["minecraft:particle_appearance_tinting"];
    $("tint").value = settings.tint || "#ffffff";
    swatches();
  }
  function fresh() {
    settings = Object.fromEntries([...SLIDERS, ...SHADES].map(([key, , , , base]) => [key, base]));
    settings.every = Math.round((item.preview.every || item.seconds) * 10) / 10;
    settings.tint = null;
    colors = new Map();
  }
  function select(entry) {
    item = entry;
    fresh();
    $("identifier").value = item.particle.particle_effect.description.identifier;
    $("body").checked = groupOf(item.name) !== "library";
    panel();
    rebuild();
    for (const card of $("grid").children) card.setAttribute("aria-pressed", card.dataset.name === item.name);
    history.replaceState(null, "", `#${item.name.replaceAll("_", "-")}`);
  }

  function filter() {
    const query = $("search").value.trim().toLowerCase();
    let shown = 0;
    for (const entry of PARTICLES) {
      const match = (group === "all" || groupOf(entry.name) === group) && `${entry.name} ${title(entry)} ${entry.about}`.toLowerCase().includes(query);
      entry.card.hidden = !match;
      shown += match;
    }
    $("none").hidden = shown > 0;
  }
  function translate() {
    document.documentElement.lang = language;
    for (const node of document.querySelectorAll("[data-t]")) node.textContent = t(node.dataset.t);
    for (const node of document.querySelectorAll("[data-label]")) node.setAttribute("aria-label", t(node.dataset.label));
    $("search").placeholder = t("search");
    $("language").textContent = t("language");
    $("pause").textContent = t(playing ? "stop" : "play");
    $("groups").innerHTML = ["all", "good", "bad", "library"].map((key) => `<button type="button" id="group-${key}" data-group="${key}" aria-pressed="${key === group}">${t(key)}</button>`).join("");
    for (const entry of PARTICLES) entry.card.lastChild.textContent = title(entry);
    if (item) panel();
    filter();
  }

  async function copy(text) {
    try {
      await navigator.clipboard.writeText(text);
      $("note").textContent = t("copied");
    } catch {
      $("note").textContent = t("blocked");
    }
  }
  function save(url, name) {
    const link = document.createElement("a");
    link.href = url;
    link.download = name;
    link.click();
  }

  const json = () => `${JSON.stringify(tuned, null, 2)}\n`;
  const file = () => tuned.particle_effect.description.identifier.split(":")[1];
  const between = (low, high) => low + (high - low) * Math.random();

  function bind() {
    $("controls").addEventListener("input", ({ target }) => {
      if (target.type === "range") {
        settings[target.id] = +target.value;
        $(`${target.id}-out`).textContent = target.value + target.dataset.unit;
        if (target.id === "zoom") return;
        if (SHADES.some(([key]) => key === target.id)) swatches();
      } else if (target.id === "tint") settings.tint = target.value;
      else if (target.type === "color") colors.set(`#${target.id.slice(6)}`, target.value);
      rebuild();
    });
    $("reset").onclick = () => { fresh(); panel(); rebuild(); };
    $("shuffle").onclick = () => {
      fresh();
      for (const [key, low, high] of [["size", 0.7, 1.6], ["amount", 0.5, 2.5], ["life", 0.7, 1.6], ["speed", 0.6, 1.8], ["spread", 0.6, 1.6]]) {
        if (!$(key).disabled) settings[key] = Math.round(between(low, high) * 20) / 20;
      }
      settings.hue = Math.round(between(-180, 180) / 5) * 5;
      if (!$("tintrow").hidden) settings.tint = hex(...fromHsl(between(0, 360), 0.8, 0.65));
      panel();
      rebuild();
    };
    $("pause").onclick = () => { playing = !playing; $("pause").textContent = t(playing ? "stop" : "play"); };
    $("restart").onclick = () => { rebuild(); playing = true; $("pause").textContent = t("stop"); };
    $("language").onclick = () => { language = language === "ko" ? "en" : "ko"; translate(); };
    $("search").addEventListener("input", filter);
    $("groups").onclick = ({ target }) => { if (target.dataset.group) { group = target.dataset.group; translate(); } };
    $("copyjson").onclick = () => copy(json());
    $("copycommand").onclick = () => copy(`/particle ${tuned.particle_effect.description.identifier} ~ ~1 ~`);
    $("savejson").onclick = () => {
      const url = URL.createObjectURL(new Blob([json()], { type: "application/json" }));
      save(url, `${file()}.json`);
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    };
    $("savepng").onclick = () => save(texture.canvas.toDataURL(), `${file()}.png`);
    addEventListener("hashchange", pick);
  }
  function pick() {
    const name = location.hash.slice(1).replaceAll("-", "_");
    select(PARTICLES.find((entry) => entry.name === name) || PARTICLES.find((entry) => entry.name === "effect_regeneration") || PARTICLES[0]);
  }

  function frame(now) {
    const passed = Math.min(0.1, (now - last) / 1000);
    last = now;
    owed += playing ? passed * +$("pace").value : 0;
    for (; owed >= Engine.TICK; owed -= Engine.TICK) scene.step();
    const view = $("view"), ratio = devicePixelRatio || 1, width = Math.round(view.clientWidth * ratio), height = Math.round(view.clientHeight * ratio);
    if (view.width !== width || view.height !== height) [view.width, view.height] = [width, height];
    draw(view, scene, texture, tuned, { scenery: $("scenery").value, body: $("body").checked, zoom: settings.zoom });
    for (const entry of PARTICLES) {
      if (!entry.near) continue;
      entry.owed += calm ? 0 : passed;
      if (entry.owed < Engine.TICK && entry.drawn) continue;
      for (; entry.owed >= Engine.TICK; entry.owed -= Engine.TICK) entry.scene.step();
      draw(entry.card.firstChild, entry.scene, entry.sheet, entry.particle, { scenery: "split" });
      entry.drawn = true;
    }
    requestAnimationFrame(frame);
  }

  async function start() {
    const watcher = new IntersectionObserver((seen) => {
      for (const { target, isIntersecting } of seen) PARTICLES.find((entry) => entry.card === target).near = isIntersecting;
    }, { rootMargin: "100px" });
    await Promise.all(PARTICLES.map((entry) => {
      entry.image = new Image();
      entry.image.src = entry.texture;
      return entry.image.decode();
    }));
    for (const entry of PARTICLES) {
      entry.palette = paletteOf(entry);
      entry.sheet = sheetOf(entry);
      entry.scene = warm(new Engine.Scene(entry.particle, entry.preview), 0.7);
      entry.owed = 0;
      entry.card = document.createElement("button");
      entry.card.type = "button";
      entry.card.dataset.name = entry.name;
      const canvas = document.createElement("canvas");
      canvas.width = canvas.height = 160;
      entry.card.append(canvas, document.createElement("span"));
      entry.card.onclick = () => {
        select(entry);
        if (innerWidth < 860) $("bench").scrollIntoView({ behavior: calm ? "auto" : "smooth" });
      };
      $("grid").append(entry.card);
      watcher.observe(entry.card);
    }
    translate();
    pick();
    bind();
    requestAnimationFrame(frame);
  }
  start();
}
