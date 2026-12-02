const { chromium } = require('playwright');
const path = require('path');
const bg = (a, b) => `<defs><radialGradient id="g" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></radialGradient></defs><rect width="1080" height="1080" fill="url(#g)"/>` +
  Array.from({ length: 17 }, (_, i) => `<line x1="${i * 66}" y1="0" x2="${i * 66}" y2="1080" stroke="#3aa8ff" stroke-opacity=".07" stroke-width="2"/><line x1="0" y1="${i * 66}" x2="1080" y2="${i * 66}" stroke="#3aa8ff" stroke-opacity=".07" stroke-width="2"/>`).join('');
const check = (x, y, r) => `<g transform="translate(${x} ${y})"><circle r="${r}" fill="#ffd23f" stroke="#0b1020" stroke-width="14"/><path d="M${-r * .45},${r * .02} L${-r * .1},${r * .38} L${r * .5},${-r * .35}" fill="none" stroke="#0b1020" stroke-width="${r * .2}" stroke-linecap="round" stroke-linejoin="round"/></g>`;
// A: character bust with smirk + check badge
const A = `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080">${bg('#1d3b78', '#0a1230')}
<path d="M120,1080 Q150,800 330,760 L750,760 Q930,800 960,1080 Z" fill="#ff7a3d"/>
<rect x="450" y="700" width="180" height="120" rx="40" fill="#e8b48a"/>
<circle cx="540" cy="470" r="290" fill="#1a1a22"/>
<ellipse cx="445" cy="470" rx="78" ry="88" fill="#fff"/><ellipse cx="655" cy="470" rx="78" ry="88" fill="#fff"/>
<circle cx="470" cy="478" r="36" fill="#111"/><circle cx="680" cy="478" r="36" fill="#111"/>
<circle cx="482" cy="462" r="11" fill="#fff"/><circle cx="692" cy="462" r="11" fill="#fff"/>
<path d="M360,372 Q440,330 520,372" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
<path d="M580,340 Q665,290 745,350" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
<path d="M440,625 Q560,690 690,600" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
${check(830, 830, 130)}</svg>`;
// B: dumbbell + check icon
const B = `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080">${bg('#2a1d4a', '#0a0816')}
<g transform="rotate(-18 540 540)"><rect x="300" y="505" width="480" height="70" rx="35" fill="#cfd6e6"/>
<rect x="190" y="400" width="110" height="280" rx="30" fill="#ff7a3d"/><rect x="130" y="440" width="70" height="200" rx="22" fill="#ffb08a"/>
<rect x="780" y="400" width="110" height="280" rx="30" fill="#ff7a3d"/><rect x="890" y="440" width="70" height="200" rx="22" fill="#ffb08a"/></g>
${check(540, 540, 190)}</svg>`;
(async () => {
  const b = await chromium.launch();
  for (const [name, svg] of [['avatar_A_character', A], ['avatar_B_dumbbell', B]]) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
    await p.setContent(`<body style="margin:0">${svg}</body>`);
    await p.screenshot({ path: path.resolve(__dirname, name + '.png') });
    await p.close();
  }
  await b.close();
})();
