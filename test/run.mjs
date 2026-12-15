// Ad-hoc scripted run: node test/run.mjs <rom> <script.json> <outdir>
// Script: array of steps, applied in order:
//   {"poke": {"cp_scr": "ow 3 1", "arts": 31}}   write variables (screen names allowed for cp_scr)
//   {"frames": n, "hold": ["right"], "press": ["a"]}   run n frames (press = first 2 frames only)
//   {"shot": "name"}   save <outdir>/name.png
//   {"peek": ["cur", "px"]}   print variables
//   {"load": "file.json"} / {"save": "file.json"}   battery RAM in/out
import fs from 'fs';
import path from 'path';
import { Console } from './harness.mjs';

const [romPath, scriptPath, outDir] = process.argv.slice(2);
const nes = new Console(romPath);
for (const step of JSON.parse(fs.readFileSync(scriptPath, 'utf8'))) {
  if (step.load) nes.setWram(JSON.parse(fs.readFileSync(step.load)));
  if (step.poke) nes.poke(step.poke);
  if (step.frames) nes.run(step.frames, step);
  if (step.shot) nes.shot(path.join(outDir, step.shot + '.png'));
  if (step.peek) console.log('frame', nes.total, step.peek.map((a) => a + '=' + nes.peek(a)).join(' '));
  if (step.save) fs.writeFileSync(step.save, JSON.stringify(nes.wram()));
}
console.log('ran', nes.total, 'frames');
