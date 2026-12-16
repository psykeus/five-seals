// CI test suite: node test/ci.mjs [build/fiveseals.nes]
// Every check drives the real ROM in jsnes and asserts on game variables. Exit code 1 on any failure.
import path from 'path';
import { fileURLToPath } from 'url';
import { Console } from './harness.mjs';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const ROM = process.argv[2] || path.join(root, 'build', 'fiveseals.nes');
const ST_PLAY = 0, ST_MSG = 1, ST_TITLE = 4;
const results = [];

function check(name, ok, detail = '') {
  results.push({ name, ok, detail });
  console.log((ok ? 'pass ' : 'FAIL ') + name + (ok ? '' : '  ' + detail));
}

function test(name, fn) {
  try { fn(); } catch (e) { check(name, false, String(e.message || e)); }
}

/* title -> new game -> close the intro message */
function boot() {
  const n = new Console(ROM);
  n.run(90).run(60, { press: ['start'] }).run(40).run(30, { press: ['a'] }).run(20);
  return n;
}

/* respawn the player on a screen via the death/checkpoint path */
function teleport(n, scr, x, y, extra = {}) {
  n.poke({ cp_scr: scr, cp_x: x * 16, cp_y: y * 16, state: 2, arts: 31, mana: 64, pmaxhp: 16, ...extra });
  n.run(110).run(40, { press: ['start'] }).run(50);
  return n;
}

function dismiss(n) { return n.run(30, { press: ['a'] }).run(20); }

const cur = (n) => n.peek('cur');

test('boot and walk north', () => {
  const n = boot();
  check('boot: playing after intro', n.peek('state') === ST_PLAY, 'state=' + n.peek('state'));
  n.run(200, { hold: ['up'] }).run(30);
  check('boot: walked from Sanctum to Crossroads', cur(n) === n.screen('ow 1 1'), 'cur=' + cur(n));
});

test('pause screen freezes play', () => {
  const n = boot();
  const x = n.peek('px');
  n.run(60, { press: ['start'] }).run(60, { hold: ['right'] });
  check('pause: player does not move while paused', n.peek('px') === x, `px ${x} -> ${n.peek('px')}`);
  n.run(10).run(60, { press: ['start'] }).run(10);
  n.run(40, { hold: ['right'] });
  check('pause: resumes', n.peek('px') !== x && n.peek('state') === ST_PLAY, 'px=' + n.peek('px'));
});

test('earth breaks cracked rock and it stays broken', () => {
  const n = teleport(boot(), 'ow 3 1', 13, 5, { art_sel: 2 });
  n.run(3, { hold: ['right'] }).run(3, { press: ['a'] }).run(40).run(90, { hold: ['right'] }).run(30);
  check('earth: crossed into the east region', cur(n) === n.screen('ow 4 1'), 'cur=' + cur(n));
  n.run(60, { hold: ['left'] }).run(30).run(60, { hold: ['left'] });
  check('earth: walked back into Bramble Pass', cur(n) === n.screen('ow 3 1') && n.peek('px') < 200,
    'cur=' + cur(n) + ' px=' + n.peek('px'));
  n.run(120, { hold: ['right'] }).run(30);
  check('shortcut: crossed again without casting', cur(n) === n.screen('ow 4 1'), 'cur=' + cur(n));
});

test('wind dash crosses a chasm', () => {
  const n = teleport(boot(), 'sky 1 1', 7, 5, { art_sel: 3 });
  n.run(2, { hold: ['up'] }).run(2, { press: ['a'] }).run(30);
  check('wind: landed beyond the chasm', n.peek('py') <= 40 && cur(n) === n.screen('sky 1 1'), 'py=' + n.peek('py'));
});

test('water quenches a flame wall', () => {
  const n = teleport(boot(), 'tide 1 1', 10, 5, { art_sel: 4 });
  n.run(3, { hold: ['right'] }).run(3, { press: ['a'] }).run(30).run(80, { hold: ['right'] }).run(30);
  check('water: walked through the doused wall', cur(n) === n.screen('tide 2 1'), 'cur=' + cur(n));
});

test('earth fills a pit', () => {
  const n = teleport(boot(), 'stone 1 1', 7, 5, { art_sel: 2 });
  n.run(3, { hold: ['right'] }).run(3, { press: ['a'] }).run(40).run(120, { hold: ['right'] }).run(30);
  check('earth: crossed the filled pit', cur(n) === n.screen('stone 2 1'), 'cur=' + cur(n));
});

test('seal gate opens with four seals', () => {
  const n = teleport(boot(), 'ow 1 2', 5, 5, { seals: 30 });
  check('seals: gate message shown', n.peek('state') === ST_MSG, 'state=' + n.peek('state'));
  dismiss(n).run(60, { hold: ['up'] }).run(80);
  check('seals: stair leads into the Loom', cur(n) === n.screen('loom 1 2'), 'cur=' + cur(n));
});

const bosses = [
  ['gale', 'ember 1 0', 1, 2, {}],
  ['serpent', 'stone 1 0', 2, 1, {}],
  ['colossus', 'sky 1 0', 3, 1, {}],
  ['drake', 'tide 1 0', 4, 1, {}],
  ['unweaver', 'loom 1 0', 1, 2, { veil_on: 1, boss_weak: 1 }],
];
for (const [name, room, right, wrong, extra] of bosses) {
  test('boss ' + name, () => {
    const n = dismiss(teleport(boot(), room, 7, 8, { art_sel: right }));
    const place = { e_x: 104, e_y: 56, e_flash: 0, e_s: 0, e_t2: 200, mana: 64, pinv: 200, pcast: 0, pdash: 0, ...extra };
    n.poke({ ...place, e_hp: 3, art_sel: wrong });
    n.run(2, { hold: ['up'] }).run(3, { press: ['a'] }).run(25);
    check(`boss ${name}: immune to the wrong Art`, n.peek('e_hp') === 3 && n.peek('e_type') !== 0, 'hp=' + n.peek('e_hp'));
    n.poke({ ...place, e_hp: 1, art_sel: right });
    n.run(2, { hold: ['up'] }).run(3, { press: ['a'] }).run(30);
    check(`boss ${name}: falls to its weakness`, n.peek('e_type') === 0, 'type=' + n.peek('e_type') + ' hp=' + n.peek('e_hp'));
    if (name === 'unweaver') {
      n.poke({ pinv: 0 });
      n.run(80, { hold: ['up'] }).run(20);
      check('ending: final seal message', n.peek('state') === ST_MSG, 'state=' + n.peek('state'));
      n.run(40, { press: ['a'] }).run(150).run(30, { press: ['start'] }).run(150).run(30, { press: ['start'] }).run(150);
      check('ending: returns to the title', n.peek('state') === ST_TITLE, 'state=' + n.peek('state'));
      // continue the finished save: the Unweaver must be back so the ending can be replayed
      const again = new Console(ROM);
      again.setWram(n.wram(80));
      again.run(90).run(60, { press: ['start'] }).run(60);
      check('ending: finished save keeps its progress', again.peek('state') !== ST_TITLE && again.peek('arts') === 31,
        `state=${again.peek('state')} arts=${again.peek('arts')}`);
      teleport(again, room, 7, 8);
      check('ending: the Unweaver returns after Continue', again.peek('e_type') !== 0, 'type=' + again.peek('e_type'));
    }
  });
}

test('save round trip (v3)', () => {
  const a = boot();
  const w = a.wram(80);
  check('save: written as format 3', String.fromCharCode(...w.slice(0, 4)) === 'FS03', JSON.stringify(w.slice(0, 4)));
  const b = new Console(ROM);
  b.setWram(w);
  b.run(90).run(60, { press: ['start'] }).run(60);
  check('save: continue lands in the Sanctum', cur(b) === b.screen('ow 1 2') && b.peek('state') !== ST_TITLE, 'cur=' + cur(b));
});

test('old save (v2) still loads', () => {
  const n = new Console(ROM);
  const w = new Array(80).fill(0);
  [70, 83, 48, 50].forEach((c, i) => { w[i] = c; });           // "FS02"
  w[4] = 10; w[5] = 7; w[6] = 1; w[7] = n.screen('stone 1 2'); w[8] = 112; w[9] = 128; w[10] = 2; w[11] = 1;
  let sum = 0x5a;
  for (let i = 4; i < 36; i++) sum = (sum + w[i]) & 0xff;
  w[36] = sum;
  n.setWram(w);
  n.run(90).run(60, { press: ['start'] }).run(60);
  check('v2 save: Arts, seals and checkpoint restored',
    n.peek('arts') === 7 && n.peek('seals') === 2 && n.peek('pmaxhp') === 10 && cur(n) === n.screen('stone 1 2'),
    `arts=${n.peek('arts')} seals=${n.peek('seals')} cur=${cur(n)}`);
});

test('random input on every playable screen', () => {
  const n = boot();
  let seed = 12345;
  const rnd = (k) => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed % k; };
  const names = Object.keys(n.screens).filter((s) => !s.startsWith('title'));
  const dirs = ['up', 'down', 'left', 'right'];
  for (const s of names) {
    teleport(n, s, 7, 5, { art_sel: rnd(5), pinv: 0 });
    for (let k = 0; k < 12; k++) {
      n.run(5 + rnd(25), { hold: rnd(5) ? [dirs[rnd(4)]] : [], press: rnd(2) ? [['a', 'b', 'select'][rnd(3)]] : [] });
    }
    n.poke({ php: 16 });
    if (n.peek('state') === ST_MSG) dismiss(n);
  }
  check(`fuzz: ${names.length} screens without a crash`, true);
});

const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length}/${results.length} checks passed`);
process.exit(failed.length ? 1 : 0);
