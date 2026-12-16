// Headless NES harness around jsnes: frame stepping, input, symbol pokes/peeks, screenshots.
// Symbol names come from the ROM's .dbg file; screen names ("ow 3 1") from build/screens.json.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { fileURLToPath, pathToFileURL } from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const jsnesDir = process.env.JSNES || path.join(here, 'node_modules', 'jsnes');
const pngDir = process.env.PNGJS || path.join(here, 'node_modules', 'pngjs');
const jsnes = await import(pathToFileURL(path.resolve(jsnesDir, 'src', 'index.js')).href);
const { PNG } = require(pngDir);

const B = jsnes.Controller;
const BUTTONS = { a: B.BUTTON_A, b: B.BUTTON_B, select: B.BUTTON_SELECT, start: B.BUTTON_START,
  up: B.BUTTON_UP, down: B.BUTTON_DOWN, left: B.BUTTON_LEFT, right: B.BUTTON_RIGHT };

export class Console {
  constructor(romPath) {
    this.frame = null;
    this.total = 0;
    this.nes = new jsnes.NES({ onFrame: (buf) => { this.frame = buf; }, onAudioSample: () => {}, emulateSound: false });
    this.nes.loadROM(fs.readFileSync(romPath).toString('binary'));
    this.syms = {};
    const dbg = romPath.replace(/\.nes$/, '.dbg');
    if (fs.existsSync(dbg)) {
      for (const line of fs.readFileSync(dbg, 'utf8').split('\n')) {
        const m = line.match(/^sym\t.*name="([^"]+)".*val=0x([0-9A-Fa-f]+)/);
        if (m) this.syms[m[1]] = parseInt(m[2], 16);
      }
    }
    const scr = path.join(path.dirname(romPath), 'screens.json');
    this.screens = fs.existsSync(scr) ? JSON.parse(fs.readFileSync(scr, 'utf8')) : {};
  }

  addr(name) {
    if (typeof name === 'number') return name;
    const [base, off] = name.split('+');
    const a = this.syms[base.startsWith('_') ? base : '_' + base];
    if (a === undefined) throw new Error('unknown symbol ' + name);
    return a + (off ? parseInt(off, 10) : 0);
  }

  screen(name) {
    if (typeof name === 'number') return name;
    const id = this.screens[name];
    if (id === undefined) throw new Error('unknown screen ' + name);
    return id;
  }

  peek(name) { return this.nes.cpu.mem[this.addr(name)]; }

  poke(values) {
    for (const [k, v] of Object.entries(values)) {
      this.nes.cpu.mem[this.addr(k)] = (k === 'cp_scr' || k === '_cp_scr') ? this.screen(v) : v;
    }
  }

  run(n, { hold = [], press = [] } = {}) {
    for (let f = 0; f < n; f++) {
      const held = new Set([...hold, ...(f < 2 ? press : [])]);
      for (const [k, v] of Object.entries(BUTTONS)) {
        if (held.has(k)) this.nes.buttonDown(1, v); else this.nes.buttonUp(1, v);
      }
      this.nes.frame();
      this.total++;
      if (this.nes.crashMessage) throw new Error('CPU crash: ' + this.nes.crashMessage);
    }
    return this;
  }

  wram(len = 256) { return Array.from(this.nes.cpu.mem.slice(0x6000, 0x6000 + len)); }

  setWram(bytes) { bytes.forEach((b, i) => { this.nes.cpu.mem[0x6000 + i] = b; }); }

  shot(file) {
    const png = new PNG({ width: 256, height: 240 });
    for (let i = 0; i < 256 * 240; i++) {
      const c = this.frame[i];
      png.data[i * 4] = c & 0xff;
      png.data[i * 4 + 1] = (c >> 8) & 0xff;
      png.data[i * 4 + 2] = (c >> 16) & 0xff;
      png.data[i * 4 + 3] = 255;
    }
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, PNG.sync.write(png));
  }
}
