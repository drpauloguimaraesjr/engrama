// @ds-adherence-ignore -- data-viz web component: SVG charts with computed coordinates
/**
 * <cpet-chart panel="…"> — renders a single normal-response CPET curve as
 * clean editorial SVG, matching the Paulo Guimarães design system palette.
 * Physiological curves are computed in-browser (ramp protocol to exhaustion).
 *
 * panels: ve | fc | vo2vco2 | equiv | vslope | vevco2 | fcvo2 | r | pet
 *         wasserman9 | vslope_big | equiv_big | o2pulse | vo2wr | fcvo2_big
 *         flowvolume
 */
(() => {
  const INK = '#1a1a18', MUT = '#78776e', BORD = '#d9d6cd', PAPER = '#fdfcf9';
  const LV1 = '#5b7553', LV2 = '#c75146';
  const GREY = '#9a978d';
  const FS = "'JetBrains Mono','Fira Code',ui-monospace,monospace";
  const FSERIF = "'Playfair Display',Georgia,serif";

  // ---- physiological model (ramp 0→250 W) ----
  const WMAX = 250, WLV1 = 125, WLV2 = 200;
  const VO2 = w => 0.5 + 0.0108 * w;                         // L/min
  const Rf  = w => 0.85 + 0.27 * Math.pow(w / WMAX, 1.7);    // RER 0.85→1.12
  const VCO2 = w => VO2(w) * Rf(w);
  const eqO2 = w => 24 + 0.00045 * Math.pow(w - WLV1, 2);    // nadir 24 @ LV1
  const eqCO2 = w => 26 + (w < WLV2 ? 0.00022 : 0.0006) * Math.pow(w - WLV2, 2); // nadir 26 @ LV2
  const VE  = w => eqCO2(w) * VCO2(w);
  const FC  = w => 80 + 0.4 * w;                             // 80→180
  const O2pulse = w => VO2(w) * 1000 / FC(w);                // mL/beat
  // PetCO2: sobe até LV1, platô isocápnico LV1→LV2, cai após LV2
  const PetCO2 = w => (w < WLV1 ? 36 + 0.064 * w : (w < WLV2 ? 44 : 44 - 0.22 * (w - WLV2)));
  // PetO2: faz o nadir (vale) no LV1 e sobe depois
  const PetO2  = w => (w < WLV1 ? 100 - 0.072 * w : 91 + 0.208 * (w - WLV1));

  const pts = (fn, xmin, xmax, n = 60) => {
    const a = [];
    for (let i = 0; i <= n; i++) { const x = xmin + (xmax - xmin) * i / n; a.push([x, fn(x)]); }
    return a;
  };
  // parametric series against VO2 x-axis
  const ptsVsVO2 = (fn, n = 60) => {
    const a = [];
    for (let i = 0; i <= n; i++) { const w = WMAX * i / n; a.push([VO2(w), fn(w)]); }
    return a;
  };

  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }

  // generic line chart -> svg string
  function chart(o) {
    const W = o.w || 300, H = o.h || 220;
    const mL = o.mL ?? 46, mR = o.mR ?? 12, mT = o.mT ?? 30, mB = o.mB ?? 34;
    const pw = W - mL - mR, ph = H - mT - mB;
    const [x0, x1] = o.xdom, [y0, y1] = o.ydom;
    const sx = v => mL + (v - x0) / (x1 - x0) * pw;
    const sy = v => mT + ph - (v - y0) / (y1 - y0) * ph;
    let s = '';
    // title
    if (o.title) s += `<text x="${mL}" y="${mT - 12}" font-family="${FS}" font-size="11" letter-spacing="0.04em" fill="${INK}">${esc(o.title)}</text>`;
    // plot frame (L + B axes)
    s += `<line x1="${mL}" y1="${mT}" x2="${mL}" y2="${mT + ph}" stroke="${BORD}" stroke-width="1"/>`;
    s += `<line x1="${mL}" y1="${mT + ph}" x2="${mL + pw}" y2="${mT + ph}" stroke="${BORD}" stroke-width="1"/>`;
    // ticks
    (o.xticks || []).forEach(t => {
      const x = sx(t);
      s += `<line x1="${x}" y1="${mT + ph}" x2="${x}" y2="${mT + ph + 4}" stroke="${MUT}" stroke-width="1"/>`;
      s += `<text x="${x}" y="${mT + ph + 16}" text-anchor="middle" font-family="${FS}" font-size="9" fill="${MUT}">${esc(t)}</text>`;
    });
    (o.yticks || []).forEach(t => {
      const y = sy(t);
      s += `<line x1="${mL - 4}" y1="${y}" x2="${mL}" y2="${y}" stroke="${MUT}" stroke-width="1"/>`;
      s += `<text x="${mL - 7}" y="${y + 3}" text-anchor="end" font-family="${FS}" font-size="9" fill="${MUT}">${esc(t)}</text>`;
    });
    // axis labels
    if (o.xlabel) s += `<text x="${mL + pw / 2}" y="${H - 4}" text-anchor="middle" font-family="${FS}" font-size="9.5" fill="${INK}">${esc(o.xlabel)}</text>`;
    if (o.ylabel) s += `<text transform="translate(11,${mT + ph / 2}) rotate(-90)" text-anchor="middle" font-family="${FS}" font-size="9.5" fill="${INK}">${esc(o.ylabel)}</text>`;
    // vertical threshold lines
    (o.vlines || []).forEach(v => {
      const x = sx(v.x);
      s += `<line x1="${x}" y1="${mT}" x2="${x}" y2="${mT + ph}" stroke="${v.color}" stroke-width="1.4" stroke-dasharray="4 3"/>`;
      if (v.label) s += `<text x="${x}" y="${mT - 3}" text-anchor="middle" font-family="${FS}" font-size="8.5" fill="${v.color}">${esc(v.label)}</text>`;
    });
    // shaded band (e.g. isocapnic buffering)
    (o.bands || []).forEach(b => {
      const bx = sx(b.x0), bw = sx(b.x1) - sx(b.x0);
      s += `<rect x="${bx}" y="${mT}" width="${bw}" height="${ph}" fill="${b.color}" opacity="0.10"/>`;
    });
    // series
    (o.series || []).forEach(se => {
      const d = se.pts.map(p => `${sx(p[0]).toFixed(1)},${sy(p[1]).toFixed(1)}`).join(' ');
      s += `<polyline points="${d}" fill="none" stroke="${se.color}" stroke-width="${se.width || 2}" stroke-linejoin="round" stroke-linecap="round" ${se.dash ? `stroke-dasharray="${se.dash}"` : ''}/>`;
      if (se.dot) { const p = se.pts[se.pts.length - 1]; s += `<circle cx="${sx(p[0])}" cy="${sy(p[1])}" r="2.6" fill="${se.color}"/>`; }
    });
    // annotations {x,y,text,color,anchor}
    (o.notes || []).forEach(nt => {
      s += `<text x="${sx(nt.x)}" y="${sy(nt.y)}" text-anchor="${nt.anchor || 'start'}" font-family="${FS}" font-size="${nt.size || 9}" fill="${nt.color || INK}">${esc(nt.text)}</text>`;
    });
    // legend (top-right)
    if (o.legend) {
      let ly = mT + 4;
      o.legend.forEach(lg => {
        s += `<line x1="${mL + pw - 68}" y1="${ly}" x2="${mL + pw - 54}" y2="${ly}" stroke="${lg.color}" stroke-width="2.4" ${lg.dash ? `stroke-dasharray="${lg.dash}"` : ''}/>`;
        s += `<text x="${mL + pw - 50}" y="${ly + 3}" font-family="${FS}" font-size="8.5" fill="${MUT}">${esc(lg.label)}</text>`;
        ly += 12;
      });
    }
    return `<svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(o.title || 'gráfico')}">${s}</svg>`;
  }

  const vL = [{ x: WLV1, color: LV1, label: 'LV1' }, { x: WLV2, color: LV2, label: 'LV2' }];

  // ---- individual panels ----
  const PANELS = {
    ve: () => chart({ title: '1 · V̇E vs carga', xdom: [0, 250], ydom: [10, 100], xticks: [0, 100, 200], yticks: [20, 60, 100], xlabel: 'Carga (W)', ylabel: 'V̇E (L/min)', vlines: vL, series: [{ pts: pts(VE, 0, 250), color: INK }] }),
    fc: () => chart({ title: '2 · FC e pulso de O₂', xdom: [0, 250], ydom: [70, 185], xticks: [0, 100, 200], yticks: [80, 130, 180], xlabel: 'Carga (W)', ylabel: 'FC (bpm)', vlines: vL, series: [{ pts: pts(FC, 0, 250), color: INK }, { pts: pts(w => 70 + (O2pulse(w) - 6) * 9, 0, 250), color: GREY, dash: '5 3' }], legend: [{ color: INK, label: 'FC' }, { color: GREY, label: 'pulso O₂', dash: '5 3' }] }),
    vo2vco2: () => chart({ title: '3 · V̇O₂ e V̇CO₂', xdom: [0, 250], ydom: [0.3, 3.6], xticks: [0, 100, 200], yticks: [1, 2, 3], xlabel: 'Carga (W)', ylabel: 'L/min', vlines: vL, series: [{ pts: pts(VO2, 0, 250), color: INK }, { pts: pts(VCO2, 0, 250), color: INK, dash: '5 3' }], legend: [{ color: INK, label: 'V̇O₂' }, { color: INK, label: 'V̇CO₂', dash: '5 3' }] }),
    equiv: () => chart({ title: '4 · Equivalentes ventilatórios', xdom: [0, 250], ydom: [22, 42], xticks: [0, 100, 200], yticks: [24, 32, 40], xlabel: 'Carga (W)', ylabel: 'V̇E / V̇gás', vlines: vL, bands: [{ x0: WLV1, x1: WLV2, color: INK }], series: [{ pts: pts(eqO2, 0, 250), color: INK }, { pts: pts(eqCO2, 0, 250), color: GREY, dash: '5 3' }], legend: [{ color: INK, label: 'V̇E/V̇O₂' }, { color: GREY, label: 'V̇E/V̇CO₂', dash: '5 3' }] }),
    vslope: () => chart({ title: '5 · V-slope (V̇CO₂ × V̇O₂)', xdom: [0.4, 3.3], ydom: [0.3, 3.6], xticks: [1, 2, 3], yticks: [1, 2, 3], xlabel: 'V̇O₂ (L/min)', ylabel: 'V̇CO₂ (L/min)', vlines: [{ x: VO2(WLV1), color: LV1, label: 'LV1' }], series: [{ pts: ptsVsVO2(VCO2), color: INK }, { pts: [[0.4, 0.4], [3.3, 3.3]], color: BORD, dash: '3 3', width: 1 }] }),
    vevco2: () => chart({ title: '6 · V̇E × V̇CO₂', xdom: [0.3, 3.6], ydom: [10, 100], xticks: [1, 2, 3], yticks: [20, 60, 100], xlabel: 'V̇CO₂ (L/min)', ylabel: 'V̇E (L/min)', vlines: [{ x: VCO2(WLV2), color: LV2, label: 'LV2' }], series: [{ pts: pts(w => [VCO2(w), VE(w)], 0, 250).map(p => p[0] ? p : p), color: INK }] }),
    fcvo2: () => chart({ title: '7 · FC × V̇O₂', xdom: [0.4, 3.3], ydom: [70, 185], xticks: [1, 2, 3], yticks: [80, 130, 180], xlabel: 'V̇O₂ (L/min)', ylabel: 'FC (bpm)', vlines: [{ x: VO2(WLV1), color: LV1 }, { x: VO2(WLV2), color: LV2 }], series: [{ pts: ptsVsVO2(FC), color: INK }] }),
    r: () => chart({ title: '8 · R (V̇CO₂/V̇O₂)', xdom: [0, 250], ydom: [0.83, 1.16], xticks: [0, 100, 200], yticks: [0.9, 1.0, 1.1], xlabel: 'Carga (W)', ylabel: 'R', vlines: vL, series: [{ pts: [[0, 1.0], [250, 1.0]], color: BORD, dash: '3 3', width: 1 }, { pts: pts(Rf, 0, 250), color: INK }] }),
    pet: () => chart({ title: '9 · Pressões expiradas', xdom: [0, 250], ydom: [30, 124], xticks: [0, 100, 200], yticks: [40, 80, 120], xlabel: 'Carga (W)', ylabel: 'mmHg', vlines: vL, bands: [{ x0: WLV1, x1: WLV2, color: INK }], series: [{ pts: pts(PetO2, 0, 250), color: INK }, { pts: pts(PetCO2, 0, 250), color: GREY, dash: '5 3' }], legend: [{ color: INK, label: 'PetO₂' }, { color: GREY, label: 'PetCO₂', dash: '5 3' }] }),
  };

  // fix vevco2 series (needs [VCO2, VE] pairs)
  PANELS.vevco2 = () => chart({ title: '6 · V̇E × V̇CO₂', xdom: [0.3, 3.6], ydom: [10, 100], xticks: [1, 2, 3], yticks: [20, 60, 100], xlabel: 'V̇CO₂ (L/min)', ylabel: 'V̇E (L/min)', vlines: [{ x: VCO2(WLV2), color: LV2, label: 'LV2' }], series: [{ pts: pts(w => w, 0, 250).map(p => [VCO2(p[0]), VE(p[0])]), color: INK }] });

  // ---- big detail panels ----
  PANELS.vslope_big = () => chart({
    w: 640, h: 380, mL: 62, mT: 24, mB: 44,
    title: 'V-slope — V̇CO₂ contra V̇O₂', xdom: [0.4, 3.3], ydom: [0.3, 3.6],
    xticks: [0.5, 1, 1.5, 2, 2.5, 3], yticks: [0.5, 1, 1.5, 2, 2.5, 3, 3.5],
    xlabel: 'V̇O₂ (L/min)', ylabel: 'V̇CO₂ (L/min)',
    vlines: [{ x: VO2(WLV1), color: LV1, label: 'LV1 (limiar anaeróbio)' }],
    series: [{ pts: [[0.4, 0.4], [3.3, 3.3]], color: BORD, dash: '4 4', width: 1 }, { pts: ptsVsVO2(VCO2), color: INK, width: 2.6, dot: true }],
    notes: [
      { x: 1.05, y: 1.35, text: 'inclinação ≈ 1  (S1)', color: MUT, size: 11 },
      { x: 2.35, y: 2.55, text: 'inclinação > 1  (S2)', color: INK, size: 11 },
    ],
  });
  PANELS.equiv_big = () => chart({
    w: 640, h: 380, mL: 56, mT: 24, mB: 44,
    title: 'Equivalentes ventilatórios — nadires de V̇E/V̇O₂ e V̇E/V̇CO₂', xdom: [0, 250], ydom: [22, 42],
    xticks: [0, 50, 100, 150, 200, 250], yticks: [24, 28, 32, 36, 40],
    xlabel: 'Carga (W)', ylabel: 'V̇E / V̇gás',
    vlines: [{ x: WLV1, color: LV1, label: 'LV1' }, { x: WLV2, color: LV2, label: 'LV2' }],
    bands: [{ x0: WLV1, x1: WLV2, color: INK }],
    series: [{ pts: pts(eqO2, 0, 250), color: INK, width: 2.4 }, { pts: pts(eqCO2, 0, 250), color: GREY, dash: '5 3', width: 2.4 }],
    notes: [{ x: 150, y: 39.4, text: 'tamponamento isocápnico', color: MUT, size: 10, anchor: 'middle' }],
    legend: [{ color: INK, label: 'V̇E/V̇O₂' }, { color: GREY, label: 'V̇E/V̇CO₂', dash: '5 3' }],
  });
  PANELS.o2pulse = () => chart({
    w: 400, h: 300, mL: 52, mT: 26, mB: 40,
    title: 'Pulso de O₂ (V̇O₂/FC)', xdom: [0, 250], ydom: [5, 17],
    xticks: [0, 100, 200], yticks: [6, 10, 14], xlabel: 'Carga (W)', ylabel: 'mL O₂/batimento',
    vlines: vL, series: [{ pts: pts(O2pulse, 0, 250), color: INK, width: 2.6, dot: true }],
    notes: [{ x: 120, y: 8.6, text: 'ascende → platô no pico', color: MUT, size: 10 }],
  });
  PANELS.vo2wr = () => chart({
    w: 400, h: 300, mL: 52, mT: 26, mB: 40,
    title: 'V̇O₂ × carga', xdom: [0, 250], ydom: [0.3, 3.4],
    xticks: [0, 100, 200], yticks: [1, 2, 3], xlabel: 'Carga (W)', ylabel: 'V̇O₂ (L/min)',
    vlines: vL, series: [{ pts: pts(VO2, 0, 250), color: INK, width: 2.6 }],
    notes: [{ x: 40, y: 2.9, text: '≈ 10 mL·min⁻¹·W⁻¹', color: MUT, size: 10 }],
  });
  PANELS.fcvo2_big = () => chart({
    w: 400, h: 300, mL: 52, mT: 26, mB: 40,
    title: 'FC × V̇O₂ (linear)', xdom: [0.4, 3.3], ydom: [70, 185],
    xticks: [1, 2, 3], yticks: [80, 130, 180], xlabel: 'V̇O₂ (L/min)', ylabel: 'FC (bpm)',
    vlines: [{ x: VO2(WLV1), color: LV1 }, { x: VO2(WLV2), color: LV2 }],
    series: [{ pts: ptsVsVO2(FC), color: INK, width: 2.6, dot: true }],
  });

  // flow-volume loop (hand-built diagram)
  PANELS.flowvolume = () => {
    const W = 640, H = 400, mL = 58, mT = 28, mB = 46, mR = 16;
    const pw = W - mL - mR, ph = H - mT - mB;
    // x: volume 0..6 L (TLC left = high vol at left visually per PDF: we plot 6→0)
    const xdom = [6, 0], ydom = [-8, 10];
    const sx = v => mL + (v - xdom[0]) / (xdom[1] - xdom[0]) * pw;
    const sy = v => mT + ph - (v - ydom[0]) / (ydom[1] - ydom[0]) * ph;
    const poly = (arr, color, w, dash) => `<polygon points="${arr.map(p => `${sx(p[0]).toFixed(1)},${sy(p[1]).toFixed(1)}`).join(' ')}" fill="none" stroke="${color}" stroke-width="${w}" ${dash ? `stroke-dasharray="${dash}"` : ''} stroke-linejoin="round"/>`;
    let s = '';
    s += `<text x="${mL}" y="${mT - 12}" font-family="${FS}" font-size="11" fill="${INK}">Alça fluxo-volume no exercício</text>`;
    // axes
    s += `<line x1="${mL}" y1="${sy(0)}" x2="${mL + pw}" y2="${sy(0)}" stroke="${BORD}" stroke-width="1"/>`;
    s += `<line x1="${mL}" y1="${mT}" x2="${mL}" y2="${mT + ph}" stroke="${BORD}" stroke-width="1"/>`;
    s += `<text x="${mL + pw / 2}" y="${H - 6}" text-anchor="middle" font-family="${FS}" font-size="9.5" fill="${INK}">Volume pulmonar (L) — TLC à esquerda, RV à direita</text>`;
    s += `<text transform="translate(13,${mT + ph / 2}) rotate(-90)" text-anchor="middle" font-family="${FS}" font-size="9.5" fill="${INK}">Fluxo (L/s) — expiração ↑ / inspiração ↓</text>`;
    // max envelope (MEFV): peak expiratory flow near high volume, tapering to RV
    const env = [[5.6, 0], [5.2, 8.6], [4.2, 7.4], [2.6, 4.6], [1.0, 1.6], [0.7, 0], [1.2, -2.2], [3.0, -5.6], [5.0, -6.4], [5.6, 0]];
    s += poly(env, INK, 2.2);
    s += `<text x="${sx(4.6)}" y="${sy(8.9)}" font-family="${FS}" font-size="9.5" fill="${INK}">envoltória máxima (MEFV)</text>`;
    // rest tidal loop (small)
    const rest = [[3.4, 0], [3.0, 1.1], [2.6, 0.9], [2.5, 0], [2.7, -0.9], [3.2, -1.0], [3.4, 0]];
    s += poly(rest, GREY, 1.6, '5 3');
    s += `<text x="${sx(2.4)}" y="${sy(1.7)}" font-family="${FS}" font-size="9" fill="${GREY}">repouso</text>`;
    // exercise tidal loop (large, within envelope)
    const ex = [[4.6, 0], [3.9, 4.2], [2.8, 3.9], [1.7, 2.0], [1.5, 0], [1.8, -2.4], [3.2, -3.4], [4.3, -2.0], [4.6, 0]];
    s += poly(ex, INK, 2);
    s += `<text x="${sx(2.5)}" y="${sy(4.5)}" font-family="${FS}" font-size="9" fill="${INK}">exercício</text>`;
    // ventilatory reserve arrow (gap between exercise peak flow and envelope)
    const rx = sx(3.6);
    s += `<line x1="${rx}" y1="${sy(4.4)}" x2="${rx}" y2="${sy(6.5)}" stroke="${LV2}" stroke-width="1.5" marker-end="url(#brArrow)"/>`;
    s += `<text x="${rx + 6}" y="${sy(5.4)}" font-family="${FS}" font-size="9" fill="${LV2}">reserva</text>`;
    s += `<text x="${rx + 6}" y="${sy(5.4) + 11}" font-family="${FS}" font-size="9" fill="${LV2}">ventilatória</text>`;
    return `<svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="alça fluxo-volume"><defs><marker id="brArrow" markerWidth="8" markerHeight="8" refX="4" refY="6" orient="auto"><path d="M1,1 L4,6 L7,1" fill="none" stroke="${LV2}" stroke-width="1.3"/></marker></defs>${s}</svg>`;
  };

  PANELS.wasserman9 = () => {
    const order = ['ve', 'fc', 'vo2vco2', 'equiv', 'vslope', 'vevco2', 'fcvo2', 'r', 'pet'];
    return `<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;border:1px solid ${BORD};padding:16px;background:${PAPER}">` +
      order.map(k => `<div style="background:#fff;border:1px solid ${BORD};padding:6px 4px">${PANELS[k]()}</div>`).join('') +
      `</div>`;
  };

  class CpetChart extends HTMLElement {
    connectedCallback() { this._render(); }
    static get observedAttributes() { return ['panel']; }
    attributeChangedCallback() { if (this.isConnected) this._render(); }
    _render() {
      const p = (this.getAttribute('panel') || 'vslope').trim();
      const fn = PANELS[p];
      this.style.display = 'block';
      this.innerHTML = fn ? fn() : `<div style="font-family:${FS};font-size:12px;color:${LV2};padding:8px">painel desconhecido: ${esc(p)}</div>`;
    }
  }
  if (!customElements.get('cpet-chart')) customElements.define('cpet-chart', CpetChart);
})();
