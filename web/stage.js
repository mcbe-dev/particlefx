const Stage = (() => {
  const FOV = (36 * Math.PI) / 180, NEAR = 0.1, FAR = 120, STRIDE = 13, TILES = 4;
  const SOLID = 0, CUT = 1, SOFT = 2;
  const VERTEX = `attribute vec3 place; attribute vec2 spot; attribute vec4 tone; attribute vec4 bounds; uniform mat4 lens; varying vec2 at; varying vec4 color; varying vec4 limits;
    void main() { gl_Position = lens * vec4(place, 1.0); at = spot; color = tone; limits = bounds; }`;
  const FRAGMENT = `precision mediump float; uniform sampler2D sheet; uniform int kind; varying vec2 at; varying vec4 color; varying vec4 limits;
    void main() {
      vec4 pixel = color;
      if (kind != ${SOLID}) pixel *= texture2D(sheet, clamp(at, limits.xy, limits.zw));
      if (kind == ${CUT}) { if (pixel.a < 0.5) discard; pixel.a = 1.0; }
      gl_FragColor = pixel;
    }`;
  const FACES = [
    [[0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], 1], [[1, 0, 0], [0, 0, 0], [0, 1, 0], [1, 1, 0], 0.88],
    [[1, 0, 1], [1, 0, 0], [1, 1, 0], [1, 1, 1], 0.76], [[0, 0, 0], [0, 0, 1], [0, 1, 1], [0, 1, 0], 0.76],
    [[0, 1, 1], [1, 1, 1], [1, 1, 0], [0, 1, 0], 1.12], [[0, 0, 0], [1, 0, 0], [1, 0, 1], [0, 0, 1], 0.6],
  ];
  const rgb = (code) => [1, 3, 5].map((i) => parseInt(code.slice(i, i + 2), 16) / 255);
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const unit = (a) => { const length = Math.hypot(...a) || 1; return a.map((axis) => axis / length); };
  const add = (a, b, by) => a.map((axis, i) => axis + b[i] * by);

  function camera({ width, height, focus, focus_z = 0, sight }, aspect, { yaw, pitch, zoom, player = false }) {
    if (player) {
      // Bedrock yaw zero looks along +Z. Keep the eye fixed when the exterior views zoom.
      return project(sight?.[0] || [0, 1.68, 0], sight?.[1] || [0, 1.68, 1], aspect, Math.tan(35 * Math.PI / 180) / Math.min(aspect, 1));
    }
    const [y, p] = [yaw, pitch].map((angle) => (angle * Math.PI) / 180), slope = Math.tan(FOV / 2);
    const distance = (1.08 * Math.max(height, width / aspect)) / (2 * slope * zoom), target = focus || [0, height * 0.36, focus_z];
    const eye = add(target, [Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)], distance);
    return project(eye, target, aspect, slope);
  }

  function project(eye, target, aspect, slope) {
    const forward = unit(add(target, eye, -1)), right = unit(cross(forward, [0, 1, 0])), up = cross(right, forward);
    const rows = [[right, 1 / (slope * aspect)], [up, 1 / slope], [forward, (FAR + NEAR) / (FAR - NEAR)], [forward, 1]];
    const shift = rows.map(([axis, by]) => -dot(axis, eye) * by);
    shift[2] -= (2 * FAR * NEAR) / (FAR - NEAR);
    return { eye, lens: [0, 1, 2].flatMap((i) => rows.map(([axis, by]) => axis[i] * by)).concat(shift) };
  }

  // MSAA can interpolate at a pixel center outside a covered triangle.
  // Clamp sampling to the edge texel centers without shrinking the sprite.
  function sampleBounds([x, y, w, h], width, height) {
    const dx = Math.min(0.5, Math.abs(w) / 2), dy = Math.min(0.5, Math.abs(h) / 2);
    return [(Math.min(x, x + w) + dx) / width, (Math.min(y, y + h) + dy) / height,
      (Math.max(x, x + w) - dx) / width, (Math.max(y, y + h) - dy) / height];
  }

  function quad(out, corners, tone, [u, v, w, h] = [0, 0, 0, 0], bounds = [0, 0, 1, 1]) {
    const spots = [[u, v + h], [u + w, v + h], [u + w, v], [u, v]];
    for (const i of [0, 1, 2, 0, 2, 3]) out.push(...corners[i], ...spots[i], ...tone, ...bounds);
  }
  function scenery(floor, figure) {
    const out = [], base = rgb(floor), dark = [...base, 1], light = [...base.map((c) => Math.min(1, c * 1.09 + 0.012)), 1];
    // Adjacent rectangles share edges, so distant floor geometry cannot occlude the checkerboard.
    const y0 = -0.004, edge = FAR * 4;
    const flat = (x, z, x1, z1, tone) => quad(out, [[x, y0, z1], [x1, y0, z1], [x1, y0, z], [x, y0, z]], tone);
    flat(-edge, -edge, edge, -TILES, dark);
    flat(-edge, TILES, edge, edge, dark);
    flat(-edge, -TILES, -TILES, TILES, dark);
    flat(TILES, -TILES, edge, TILES, dark);
    for (let x = -TILES; x < TILES; x++) {
      for (let z = -TILES; z < TILES; z++) flat(x, z, x + 1, z + 1, (x + z) % 2 ? light : dark);
    }
    return boxes(figure, 1, out);
  }
  function boxes(figure, alpha, out = []) {
    for (const [x, y, w, h, color, d, z = 0] of figure) {
      for (const [a, b, c, e, shade] of FACES) {
        const corners = [a, b, c, e].map(([i, j, k]) => [x + i * w, y + j * h, z + (k - 0.5) * d]);
        quad(out, corners, [...rgb(color).map((channel) => Math.min(1, channel * shade)), alpha]);
      }
    }
    return out;
  }
  // Use the same local X/Y axes in WebGL and the 2D fallback.
  function axes(normal, rotation) {
    const toward = unit(normal);
    const vertical = Math.abs(toward[1]) > 0.99999;
    const side = unit(cross(vertical ? [0, 0, 1] : [0, 1, 0], toward)), rise = cross(toward, side);
    const turn = rotation * Math.PI / 180, cos = Math.cos(turn), sin = Math.sin(turn);
    return {
      right: side.map((axis, i) => axis * cos + rise[i] * sin),
      up: rise.map((axis, i) => rise[i] * cos - side[i] * sin),
    };
  }
  function facesViewer(normal, view = [0, 0, 1]) {
    return !normal || dot(normal, view) > 0;
  }
  function billboards(shown, uv, eye, solid) {
    const out = [], { floor, front = 0 } = shown.preview, far = (particle) => Math.hypot(...add(particle.place, eye, -1));
    const placed = shown.particles.map(({ position: [x, y, z], ...rest }) => ({ ...rest, place: [x, y + floor, z + front] }));
    for (const { place, size: [w, h], rotation, color, rect, normal } of placed.sort((a, b) => far(b) - far(a))) {
      const view = add(eye, place, -1);
      if (!facesViewer(normal, view)) continue;
      const { right, up } = axes(normal || view, rotation);
      const corner = (a, b) => add(add(place, right, a * w), up, b * h);
      const [tw, th] = [uv.texture_width || 1, uv.texture_height || 1];
      quad(out, [corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)], solid ? [...color.slice(0, 3), 1] : color,
        [rect[0] / tw, rect[1] / th, rect[2] / tw, rect[3] / th], sampleBounds(rect, tw, th));
    }
    return out;
  }

  const diagonal = [35, 22];
  // The detail view also uses a player for aim and scale. Only keep it on
  // the shelf when the effect actually surrounds the body.
  const enclosures = new Set(["glacier_lock", "lotus_refuge", "seraph_mantle", "storm_lock", "sunward"]);
  // These sprites spin in place rather than orbiting the player.
  const selfSpinning = new Set(["effect_darkness", "effect_wind_charged"]);
  function thumbnail({ name, tags, preview }) {
    const orbitsPlayer = tags.includes("orbit") && !selfSpinning.has(name);
    const body = preview.body && (orbitsPlayer || enclosures.has(name));
    return { yaw: diagonal[0], pitch: diagonal[1], body, zoom: body ? 1.1 : 1 };
  }

  // WebGL viewports use a bottom-left origin.
  function views(width, height, { mode, layout, yaw, pitch }) {
    if (mode === "first") return [[0, 0, width, height, 180, 0, true]];
    if (mode === "front") return [[0, 0, width, height, 0, 4]];
    if (mode === "diagonal") return [[0, 0, width, height, ...diagonal]];
    if (mode === "top") return [[0, 0, width, height, 45, 64]];
    if (mode === "four") {
      const x = Math.floor(width / 2), y = Math.floor(height / 2);
      // WebGL starts at the bottom left. Only the upper-left panel hides the player.
      return [[0, y, x, height - y, 180, 0, true], [x, y, width - x, height - y, 0, 4],
        [0, 0, x, y, ...diagonal], [x, 0, width - x, y, 45, 64]];
    }
    if (mode !== "three") return [[0, 0, width, height, yaw, pitch]];
    if (layout !== "split") {
      const third = Math.floor(width / 3);
      return [[0, 0, third, height, 0, 4], [third, 0, width - third * 2, height, ...diagonal],
        [width - third, 0, third, height, 45, 64]];
    }
    const x = Math.floor(width / 2), y = Math.floor(height / 2);
    return [[0, y, width, height - y, 0, 4], [0, 0, x, y, ...diagonal], [x, 0, width - x, y, 45, 64]];
  }

  function create(canvas, smooth, alpha = false) {
    const gl = canvas.getContext("webgl", { alpha, antialias: smooth });
    if (!gl) return null;
    let place, loaded, textures;
    function setup() {
      const program = gl.createProgram();
      for (const [type, source] of [[gl.VERTEX_SHADER, VERTEX], [gl.FRAGMENT_SHADER, FRAGMENT]]) {
        const shader = gl.createShader(type);
        gl.shaderSource(shader, source);
        gl.compileShader(shader);
        gl.attachShader(program, shader);
      }
      gl.linkProgram(program);
      gl.useProgram(program);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      for (const [name, count, offset] of [["place", 3, 0], ["spot", 2, 3], ["tone", 4, 5], ["bounds", 4, 9]]) {
        const slot = gl.getAttribLocation(program, name);
        gl.enableVertexAttribArray(slot);
        gl.vertexAttribPointer(slot, count, gl.FLOAT, false, STRIDE * 4, offset * 4);
      }
      textures = new WeakMap();
      gl.enable(gl.DEPTH_TEST);
      place = Object.fromEntries(["lens", "kind"].map((name) => [name, gl.getUniformLocation(program, name)]));
      loaded = null;
    }
    function render(vertices, kind) {
      gl.uniform1i(place.kind, kind);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(vertices), gl.DYNAMIC_DRAW);
      gl.drawArrays(gl.TRIANGLES, 0, vertices.length / STRIDE);
    }
    setup();
    canvas.addEventListener("webglcontextlost", (event) => event.preventDefault());
    canvas.addEventListener("webglcontextrestored", setup);

    return function draw(shown, sheet, file, { colors: [sky, floor], figure, target = [], yaw, pitch, zoom, mode, layout, transparent, hideParticles, hideModel, overlay = false }) {
      if (gl.isContextLost()) return;
      const effect = file.particle_effect, { material } = effect.description.basic_render_parameters;
      const { uv } = effect.components["minecraft:particle_appearance_billboard"], solid = material === "particles_alpha" || material === "particles_opaque";
      if (loaded !== sheet) {
        // Share the renderer across cards without uploading every atlas every frame.
        const cached = textures.get(sheet);
        const texture = cached || gl.createTexture();
        gl.bindTexture(gl.TEXTURE_2D, texture);
        if (!cached) {
          for (const key of ["TEXTURE_MIN_FILTER", "TEXTURE_MAG_FILTER"]) gl.texParameteri(gl.TEXTURE_2D, gl[key], gl.NEAREST);
          for (const key of ["TEXTURE_WRAP_S", "TEXTURE_WRAP_T"]) gl.texParameteri(gl.TEXTURE_2D, gl[key], gl.CLAMP_TO_EDGE);
          gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, sheet.canvas);
          textures.set(sheet, texture);
        }
        loaded = sheet;
      }
      gl.depthMask(true);
      if (transparent) gl.clearColor(0, 0, 0, 0);
      else gl.clearColor(...rgb(sky), 1);
      if (!overlay) gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      const translucent = !hideModel && shown.markers?.length && shown.markerAlpha < 1;
      const backdrop = boxesToDraw => transparent ? boxes(boxesToDraw, 1) : scenery(floor, boxesToDraw);
      const background = backdrop(hideModel || translucent ? [] : figure.concat(target));
      const markers = translucent && boxes(figure, shown.markerAlpha);
      for (const [x, y, width, height, azimuth, elevation, player] of views(canvas.width, canvas.height, { mode, layout, yaw, pitch })) {
        const { eye, lens } = camera(shown.preview, width / height, { yaw: azimuth, pitch: elevation, zoom, player });
        // Raise the two lower views without changing perspective or magnification.
        if (mode === "three" && layout === "split" && y === 0) {
          const lift = x === 0 ? 0.09 : 0.03;
          for (let j = 1; j < lens.length; j += 4) lens[j] += 2 * lift * lens[j + 2];
        }
        gl.viewport(x, y, width, height);
        gl.disable(gl.BLEND);
        gl.depthMask(true);
        gl.uniformMatrix4fv(place.lens, false, lens);
        if (!overlay) render(player && !shown.markers?.length && !hideModel ? backdrop(target) : background, SOLID);
        if (!solid) {
          gl.enable(gl.BLEND);
          gl.blendFuncSeparate(gl.SRC_ALPHA, material === "particles_add" ? gl.ONE : gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
          gl.depthMask(false);
        }
        if (!hideParticles) render(billboards(shown, uv, eye, solid), solid ? CUT : SOFT);
        if (markers) {
          // Blend only the nearest surface of each cube, leaving the beam visible through it.
          gl.depthMask(true);
          gl.colorMask(false, false, false, false);
          render(markers, SOLID);
          gl.colorMask(true, true, true, true);
          gl.depthFunc(gl.EQUAL);
          gl.enable(gl.BLEND);
          gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
          render(markers, SOLID);
          gl.depthFunc(gl.LESS);
        }
      }
    };
  }

  return { axes, facesViewer, views, camera, sampleBounds, thumbnail, create };
})();

if (typeof module !== "undefined") module.exports = Stage;
