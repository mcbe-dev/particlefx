// Offline WebGL capture. Recipes are passed as data, never inserted into script text.
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright-core");

async function capture({ entries, settings, out }) {
  const browser = await chromium.launch({ args: ["--enable-unsafe-swiftshader"] });
  const timer = entries.some(e => e.external) ? setTimeout(() => browser.close(), 30000) : null;
  try {
    const page = await browser.newPage({ offline: true });
    await page.route("**/*", route => route.abort());
    for (const file of ["engine.js", "rig.js", "stage.js", "preview.js"])
      await page.addScriptTag({ path: path.join(__dirname, file) });
    await page.evaluate(async ({ entries, settings }) => {
      const timelines = await Promise.all(entries.map(entry => Preview.timeline(entry, settings)));
      // Sample alpha only once per distinct UV rectangle, including event children.
      const blanks = settings.audit && entries.map(entry => {
        const sheet = Preview.sheetOf(entry).canvas, context = sheet.getContext("2d");
        const data = context.getImageData(0,0,sheet.width,sheet.height).data;
        const cache = new Map();
        return p => {
          const [x,y,w,h] = p.rect;
          const left = Math.max(0,Math.floor(Math.min(x,x+w))), top = Math.max(0,Math.floor(Math.min(y,y+h)));
          const right = Math.min(sheet.width,Math.ceil(Math.max(x,x+w)));
          const bottom = Math.min(sheet.height,Math.ceil(Math.max(y,y+h)));
          const key = [left,top,right,bottom].join(",");
          if (cache.has(key)) return cache.get(key);
          let clear = true;
          for (let j=top; j<bottom && clear; j++) for (let i=left; i<right; i++) {
            if (data[4*(j*sheet.width+i)+3]) { clear=false; break; }
          }
          cache.set(key,clear);
          return clear;
        };
      });
      const rotated = settings.checkYaw ? await Preview.timeline(entries[0], { ...settings, yaw:90 }) : null;
      const canvas = document.createElement("canvas"), copy = document.createElement("canvas");
      canvas.width = canvas.height = copy.width = copy.height = settings.size;
      const render = Stage.create(canvas, true, settings.transparent);
      if (!render) throw Error("WebGL is unavailable in Chromium");
      const ctx = copy.getContext("2d", { willReadFrequently: true });
      ctx.globalCompositeOperation = "copy";
      const pixels = () => {
        ctx.drawImage(canvas, 0, 0);
        return ctx.getImageData(0, 0, canvas.width, canvas.height).data;
      };
      const period = Preview.synchronize(timelines);
      const duration = settings.seconds || period;
      const times = settings.at || Array.from({ length: settings.frames }, (_, i) =>
        Math.max(1 / settings.fps, duration * (i + 0.5) / settings.frames));
      window.plan = { duration, times, tracks: timelines.map(t => ({ options:t.options, repeat:t.duration })) };
      window.sample = (track, time) => {
        const frame = timelines[track].seek(time);
        const positions = frame.shown.particles.map(p => p.position);
        const bounds = positions.length ? [0, 1, 2].map(axis => {
          const values = positions.map(p => p[axis]);
          return [Math.min(...values), Math.max(...values)];
        }) : null;
        const audit = {};
        if (settings.audit) {
          const entry = entries[track], layers = [entry, ...(entry.children || [])];
          const w = Math.max(...layers.map(e => e.image.width));
          const h = layers.reduce((total,e) => total + e.image.height, 0);
          audit.blankUV = frame.shown.particles.filter(blanks[track]).length;
          audit.invalid = frame.shown.particles.some(p => {
            const [x,y,dx,dy] = p.rect;
            return ![...p.position,...p.size,...p.rect,...p.color,p.rotation,...(p.normal || [])].every(Number.isFinite) ||
              Math.min(x,y,x+dx,y+dy) < -1e-5 || Math.max(x,x+dx) > w+1e-5 || Math.max(y,y+dy) > h+1e-5;
          });
          if (rotated) {
            const other = rotated.seek(time).shown.particles;
            audit.yawMismatch = other.length !== positions.length || positions.some(([x,y,z], i) => {
              const [a,b,c] = other[i].position;
              return Math.hypot(a+z, b-y, c-x) > 0.03;
            });
          }
        }
        const views = {};
        for (const view of settings.views) {
          const opts = { transparent:settings.transparent, hideModel:settings.transparent };
          frame.draw(render, view, { ...opts, hideParticles:true });
          const base = pixels();
          let unobstructed;
          if (settings.audit) {
            frame.draw(render, view, { ...opts, hideParticles:true, hideModel:true });
            const plain = pixels();
            frame.draw(render, view, { ...opts, hideModel:true });
            const bare = pixels();
            unobstructed = 0;
            for (let i = 0; i < bare.length; i += 4)
              if (bare[i] !== plain[i] || bare[i+1] !== plain[i+1] ||
                  bare[i+2] !== plain[i+2] || bare[i+3] !== plain[i+3]) unobstructed++;
          }
          frame.draw(render, view, opts);
          const current = pixels();
          const size = settings.size;
          const lo = Math.floor(size*.4), hi = size-lo;
          let center = 0;
          let count = 0, left = size, top = size, right = -1, bottom = -1;
          for (let i = 0; i < base.length; i += 4) {
            if (base[i] === current[i] && base[i+1] === current[i+1] &&
                base[i+2] === current[i+2] && base[i+3] === current[i+3]) continue;
            const x = (i / 4) % size, y = Math.floor(i / 4 / size);
            count++;
            if (x >= lo && x < hi && y >= lo && y < hi) center++;
            left = Math.min(x,left); right = Math.max(x,right);
            top = Math.min(y,top); bottom = Math.max(y,bottom);
          }
          views[view] = { pixels:count, centerCoverage:center/((hi-lo)**2), unobstructed, box:count ? [left,top,right,bottom] : null,
            png:copy.toDataURL().split(",")[1] };
        }
        return { ...audit, requested:time, time:frame.time, span:frame.span, particles:positions.length, bounds, views };
      };
    }, { entries, settings });
    const plan = await page.evaluate(() => window.plan);
    for (const [i, track] of plan.tracks.entries()) {
      track.samples = [];
      for (const [j, time] of plan.times.entries()) {
        const result = await page.evaluate(([i, time]) => window.sample(i, time), [i,time]);
        for (const [view, data] of Object.entries(result.views)) {
          data.file = (i + 1) + "-" + view + "-" + String(j + 1).padStart(2,"0") + ".png";
          fs.writeFileSync(path.join(out, data.file), Buffer.from(data.png, "base64"));
          delete data.png;
        }
        track.samples.push(result);
      }
    }
    return { ...plan, chromium:browser.version() };
  } finally {
    clearTimeout(timer);
    await browser.close();
  }
}

capture(JSON.parse(fs.readFileSync(0, "utf8"))).then(result => {
  process.stdout.write(JSON.stringify(result));
}).catch(error => {
  console.error(error);
  process.exitCode = 1;
});
