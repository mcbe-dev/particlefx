// Replay one cast using the chamber's camera, aspect ratio and observed timestamps.
const fs = require("node:fs"), path = require("node:path");
const { chromium } = require("playwright-core");

async function replay({ jobs, folder }) {
  const browser = await chromium.launch({args:["--enable-unsafe-swiftshader"]});
  try {
    const page = await browser.newPage({offline:true});
    for (const file of ["engine","rig","stage","preview"])
      await page.addScriptTag({path:path.join(__dirname,file+".js")});
    await page.evaluate(() => {
      const canvas = document.createElement("canvas"), draw = Stage.create(canvas,true,true);
      window.cast = async ({ entry, times, size, camera }) => {
        [canvas.width,canvas.height] = size;
        entry.preview.every = 0;
        const t = await Preview.timeline(entry, {model:"none", seed:42, fps:60});
        return times.map(seconds => {
          const frame = t.seek(seconds);
          frame.shown.preview.sight = camera;
          frame.draw(draw,"first",{hideModel:true,transparent:true});
          return canvas.toDataURL().split(",")[1];
        });
      };
    });
    for (const job of jobs) {
      const frames = await page.evaluate(job => window.cast(job),job);
      frames.forEach((data,i) => fs.writeFileSync(path.join(folder,job.entry.name+"-"+i+".png"),Buffer.from(data,"base64")));
    }
  } finally { await browser.close(); }
}

replay(JSON.parse(fs.readFileSync(0,"utf8"))).catch(e => {console.error(e);process.exitCode=1;});
