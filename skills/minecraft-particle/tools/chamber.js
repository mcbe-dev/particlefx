// Install only in an isolated, disposable test world. Four rooms keep separate casts apart.
import { system, world } from "@minecraft/server";
const plan = /*PLAN*/{};
const sides = ["-24 -1 -24 24 -1 24", "-24 26 -24 24 26 24", "-24 1 -24 24 25 -24",
  "-24 1 24 24 25 24", "-24 1 -23 -24 25 23", "24 1 -23 24 25 23"];
let age = 0, last = 0;
const setup = system.runInterval(() => {
  const player = world.getAllPlayers()[0];
  if (!player) return;
  const run = command => player.runCommand(command);
  if (age < 60 && age%20 === 0) run("tp @s 0 73 0");
  if (age === 60) for (const command of ["difficulty peaceful","gamerule domobspawning false",
    "gamerule sendcommandfeedback false","gamerule dodaylightcycle false","gamerule doweathercycle false",
    "time set noon","weather clear","hud @s hide all","tp @s 0 72 0 0 0"]) run(command);
  if (age >= 65 && age < 89) {
    const i = age - 65, floor = 90 + Math.floor(i/6)*29;
    run("fill " + sides[i%6].split(" ").map((v,j) => j%3 === 1 ? floor+Number(v) : v).join(" ") + " black_concrete");
  }
  if (age === 92) for (const f of [91,120,149,178]) run("fill -6 "+f+" -6 6 "+f+" 6 light_block_15");
  if (++age > 94) system.clearRun(setup);
}, 1);

system.afterEvents.scriptEventReceive.subscribe(event => {
  if (event.id !== "fx:run" || age < 94) return;
  const [mode, index, name] = event.message.split(" ");
  if (!Object.hasOwn(plan,name) || !/^\d+$/.test(index)) return;
  const player = world.getAllPlayers()[0], spec = plan[name], floor = 90 + (+index%4)*29;
  const pos = ([x,y,z]) => [x+.5,y+floor,z+.5].join(" ");
  player.runCommand("camera @s set minecraft:free pos " + pos(spec.camera[0]) + " facing " + pos(spec.camera[1]));
  const token = ++last;
  if (mode === "diag") system.runTimeout(() => {
    if (token === last) player.dimension.spawnParticle("mcfx:"+name,{x:.5,y:floor+spec.floor,z:.5+spec.front});
  },15);
});
