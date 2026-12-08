const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/5e2c54ef-ff4a-4136-a65f-6a019722cf8a_d2aa73d3-592e-4e0f-a397-a1b8c72347d0/pptx/scripts/apply_theme.js');
const D = require('./data.json');

const THEME = { name: 'Dhaka Thermograph', headFontFace: 'Arial', bodyFontFace: 'Calibri',
  colors: { dk1: '13293D', lt1: 'FFFFFF', dk2: '4A5A6A', lt2: 'EEF2F6', accent1: 'E2572A', accent2: '2A78D6',
            accent3: '7FD1A8', accent4: 'B3C3D3', accent5: 'F4A07E', accent6: 'B8441B', hlink: '2A78D6', folHlink: '4A5A6A' } };
const HEX = { ink: '13293D', soft: '4A5A6A', pen: 'E2572A', pentext: 'B8441B', model: '2A78D6', grid: 'E3E8EE',
  nink: 'EEF2F6', nsoft: 'B3C3D3', green: '7FD1A8', peach: 'F4A07E', night: '13293D', grey: '8A96A3', band: '9EC3EE' };

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.33 x 7.5
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = 'Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk: Progress update';
pres.author = 'Anusha A. Karve';
const C = pres.SchemeColor;

pres.defineSlideMaster({ title: 'DARK', background: { color: HEX.night },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.4, w: 12.1, h: 1.2, fontFace: 'Arial', fontSize: 32, bold: true, color: C.background1, align: 'left', valign: 'top', margin: 0 }, text: '' } }],
  slideNumber: { x: 12.4, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: HEX.nsoft } });
pres.defineSlideMaster({ title: 'CONTENT', background: { color: 'FFFFFF' },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 12.1, h: 0.75, fontFace: 'Arial', fontSize: 32, bold: true, color: C.text1, align: 'left', valign: 'top', margin: 0 }, text: '' } }],
  slideNumber: { x: 12.4, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: HEX.soft } });

const lineOpts = (extra) => Object.assign({
  catAxisLabelColor: HEX.soft, valAxisLabelColor: HEX.soft, catAxisLabelFontSize: 10, valAxisLabelFontSize: 10,
  catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', catAxisLineShow: false, valAxisLineShow: false,
  valGridLine: { color: HEX.grid, size: 0.5 }, catGridLine: { style: 'none' }, catAxisTickLblSkip: 1,
  lineDataSymbol: 'none', showLegend: false, catAxisOrientation: 'minMax', valAxisLabelFormatCode: '0" °C"' }, extra);

function steps(slide, items, x, y, w, size, color, sub) {
  const runs = [];
  items.forEach(([head, eq], i) => {
    runs.push({ text: head, options: { bold: true, fontSize: size, color, bullet: { type: 'number' }, paraSpaceBefore: i ? 14 : 0, breakLine: true } });
    runs.push({ text: eq, options: { fontSize: size - 3.5, color: sub, indentLevel: 1, bullet: false, breakLine: i < items.length - 1 } });
  });
  slide.addText(runs, { x, y, w, h: 5.6, valign: 'top', margin: 0, isTextBox: true, objectName: 'steps' });
}

// ---------- Slide 1 ----------
{
  const s = pres.addSlide({ masterName: 'DARK' });
  s.addText('Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk', { placeholder: 'title' });
  s.addText('Anusha A. Karve · Advisor: Prof. Naveen K. Vaidya · DiMo Lab, San Diego State University', { x: 0.6, y: 1.55, w: 12.1, h: 0.35, fontSize: 14, color: HEX.nsoft, margin: 0, isTextBox: true });
  s.addText([{ text: 'Progress update', options: { bold: true, color: HEX.peach } }, { text: ' · Today: Part 1, a model of Dhaka’s temperature, and a neural network that predicts it', options: { color: HEX.nink } }],
    { x: 0.6, y: 1.95, w: 12.1, h: 0.4, fontSize: 15, margin: 0, isTextBox: true });
  s.addText('WHY WE CARE', { x: 0.6, y: 2.65, w: 5, h: 0.3, fontSize: 12, bold: true, color: HEX.peach, charSpacing: 2, margin: 0, isTextBox: true });
  s.addText('321,179', { x: 0.6, y: 2.95, w: 5.2, h: 0.85, fontSize: 54, bold: true, fontFace: 'Arial', color: HEX.peach, margin: 0, isTextBox: true });
  s.addText('people went to hospital with dengue in Bangladesh in 2023, the worst year on record. (Source: Bangladesh health department, DGHS)', { x: 0.6, y: 3.8, w: 5.3, h: 0.65, fontSize: 13, color: HEX.nsoft, margin: 0, isTextBox: true });
  s.addText([
    { text: 'Dengue spreads through mosquito bites.', options: { bullet: true, breakLine: true } },
    { text: 'How many mosquitoes there are depends on how hot it is.', options: { bullet: true, breakLine: true } },
    { text: 'In Dhaka, the temperature jumps up and down every day; it is not a smooth curve.', options: { bullet: true, breakLine: true } },
    { text: 'Most models use a smooth average and miss these jumps; our model includes them.', options: { bullet: true } }],
    { x: 0.6, y: 4.6, w: 5.3, h: 2.3, fontSize: 15, color: HEX.nink, paraSpaceAfter: 6, valign: 'top', margin: 0, isTextBox: true });
  s.addText('Temperature in Dhaka, 2022–2024', { x: 6.4, y: 2.65, w: 6.3, h: 0.3, fontSize: 14, bold: true, color: HEX.nink, margin: 0, isTextBox: true });
  s.addChart(pres.charts.LINE, [
    { name: 'Real temperature', labels: D.dates, values: D.T },
    { name: 'Our model', labels: D.dates, values: D.one },
    { name: 'Smooth average', labels: D.dates, values: D.smooth }],
    lineOpts({ x: 6.3, y: 3.0, w: 6.5, h: 3.5, chartColors: [HEX.grey, HEX.pen, HEX.nink], lineSize: 1,
      catAxisLabelColor: HEX.nsoft, valAxisLabelColor: HEX.nsoft, valGridLine: { color: '2A3F52', size: 0.5 },
      valAxisMinVal: 10, valAxisMaxVal: 35, valAxisMajorUnit: 5, showLegend: true, legendPos: 'b', legendColor: HEX.nink, legendFontSize: 11, legendFontFace: '+mn-lt',
      objectName: 'chart-temperature' }));
}

// ---------- Slide 2 ----------
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('How We Model Dhaka’s Temperature', { placeholder: 'title' });
  steps(s, [
    ['Temperature = a normal level + a summer–winter swing + a day–night swing', 'T(t) = Tm + A(t) + B(t)'],
    ['Each swing goes up and down like a wave; its amplitude is how far it goes up or down', 'A(t) = εm(t) sin θm(t),   B(t) = εd(t) sin θd(t)'],
    ['If the amplitude gets too big or too small, it slowly goes back to normal', 'dεm = rm (ε̄m − εm) dt   (same for εd)'],
    ['Add small random kicks every day, so the temperature jumps like real weather', 'dA = [ rm ε̄m sin θm − rm A + (2π/365) A cos θm / sin θm ] dt + σm dWm   ·   “Stochastic” simply means random: the σ dW part.']
  ], 0.6, 1.55, 5.6, 16, HEX.ink, HEX.pentext);
  s.addText('Our model run 200 times vs the real temperature, 2022–2024', { x: 6.6, y: 1.35, w: 6.2, h: 0.3, fontSize: 14, bold: true, color: HEX.ink, margin: 0, isTextBox: true });
  s.addChart(pres.charts.LINE, [
    { name: 'Model: lowest 2.5%', labels: D.dates, values: D.lo },
    { name: 'Model: highest 2.5%', labels: D.dates, values: D.hi },
    { name: 'Real temperature', labels: D.dates, values: D.T }],
    lineOpts({ x: 6.5, y: 1.7, w: 6.4, h: 4.6, chartColors: [HEX.band, HEX.band, HEX.ink], lineSize: 1.25,
      valAxisMinVal: 10, valAxisMaxVal: 40, valAxisMajorUnit: 5, objectName: 'chart-band' }));
  s.addText([{ text: 'Light blue lines: ', options: { bold: true, color: HEX.model } }, { text: 'in 95 of every 100 model runs, the temperature stays between them.  ', options: { color: HEX.soft } },
             { text: 'Dark line: ', options: { bold: true, color: HEX.ink } }, { text: 'the real temperature.', options: { color: HEX.soft } }],
    { x: 6.6, y: 6.35, w: 6.2, h: 0.6, fontSize: 12, margin: 0, isTextBox: true });
}

// ---------- Slide 3 ----------
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('Fitting the Model to Dhaka Data', { placeholder: 'title' });
  steps(s, [
    ['We use 3 years of real Dhaka temperatures (1,096 days)', 'each day’s average, highest and lowest temperature, 2022–2024'],
    ['The normal level is just the average of all days: 27.11 °C', 'Tm = average of all Ti'],
    ['We fit a smooth wave through the data to get the summer–winter swing', 'Ti ≈ β0 + β1 sin(ωti) + β2 cos(ωti)  →  amplitude 4.54 °C; highest point each year in early July'],
    ['We measure how fast the temperature returns to normal, and how big the random kicks are', 'line: return speed rm = 0.111 per day;  spread of the dots: kick size σm = 1.037'],
    ['The day–night swing is half the gap between each day’s highest and lowest temperature', 'εd,i = (Ti max − Ti min)/2 → average 3.86 °C; same method: rd = 0.278, σd = 0.884; hottest time of day (3 PM) assumed']
  ], 0.6, 1.55, 5.6, 15, HEX.ink, HEX.pentext);
  s.addText('Steps 1–3: real data, normal level and fitted wave', { x: 6.6, y: 1.25, w: 6.2, h: 0.3, fontSize: 13, bold: true, color: HEX.ink, margin: 0, isTextBox: true });
  s.addChart(pres.charts.LINE, [
    { name: 'Real daily average', labels: D.dates, values: D.T },
    { name: 'Normal level 27.11 °C', labels: D.dates, values: D.T.map(() => 27.11) },
    { name: 'Fitted wave (amplitude 4.54 °C)', labels: D.dates, values: D.smooth }],
    lineOpts({ x: 6.5, y: 1.55, w: 6.4, h: 2.5, chartColors: [HEX.grey, HEX.pen, HEX.model], lineSize: 1.25,
      valAxisMinVal: 10, valAxisMaxVal: 35, valAxisMajorUnit: 5, showLegend: true, legendPos: 'b', legendFontSize: 10, legendFontFace: '+mn-lt', legendColor: HEX.soft, objectName: 'chart-fit' }));
  s.addText('Step 4: each dot is one day; the orange line is the pull back to normal', { x: 6.6, y: 4.2, w: 6.2, h: 0.3, fontSize: 13, bold: true, color: HEX.ink, margin: 0, isTextBox: true });
  s.addChart(pres.charts.SCATTER, [
    { name: 'X', values: D.X },
    { name: 'One day', values: D.Y },
    { name: 'Pull back (0.111 per day)', values: D.line }],
    { x: 6.5, y: 4.5, w: 6.4, h: 2.55, chartColors: [HEX.band, HEX.pen], lineSize: 0, lineDataSymbol: 'circle', lineDataSymbolSize: 3,
      showLegend: true, legendPos: 'r', legendFontSize: 10, legendFontFace: '+mn-lt', legendColor: HEX.soft,
      valAxisLabelColor: HEX.soft, catAxisLabelColor: HEX.soft, valAxisLabelFontSize: 9, catAxisLabelFontSize: 9, valAxisLabelFontFace: '+mn-lt', catAxisLabelFontFace: '+mn-lt',
      valGridLine: { color: HEX.grid, size: 0.5 }, catGridLine: { style: 'none' }, catAxisLabelPos: 'low', valAxisLabelPos: 'low', valAxisCrossesAt: -6, catAxisCrossesAt: -6, valAxisLabelFormatCode: '0', catAxisLabelFormatCode: '0', valAxisMajorUnit: 2, catAxisMajorUnit: 3, valAxisMinVal: -6, valAxisMaxVal: 4, catAxisMinVal: -6, catAxisMaxVal: 7,
      showCatAxisTitle: true, catAxisTitle: 'how far the day is below the smooth wave (°C)', catAxisTitleFontSize: 10, catAxisTitleColor: HEX.soft,
      showValAxisTitle: true, valAxisTitle: 'change by next day (°C)', valAxisTitleFontSize: 10, valAxisTitleColor: HEX.soft, objectName: 'chart-scatter' });
}

// ---------- Slide 4 ----------
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('MINN for the Temperature Model', { placeholder: 'title' });
  s.addText([{ text: 'MINN', options: { bold: true, color: HEX.ink } }, { text: ' = Math-model Informed Neural Network: a neural network that learns from our temperature equation (slide 2), not only from data.   ', options: { color: HEX.soft } },
             { text: 'Done: built and trained for temperature', options: { bold: true, color: '1F6B45', highlight: 'E6F4EC' } }],
    { x: 0.6, y: 1.05, w: 12.1, h: 0.4, fontSize: 13, margin: 0, isTextBox: true });
  steps(s, [
    ['Input: a day in Dhaka and its temperature', 'how far it is from the normal level (A), the day–night amplitude (εd), and how many days ahead (s)'],
    ['A neural network turns this into a prediction', 'a flexible formula with many adjustable numbers'],
    ['Output: the predicted temperature 1 and 7 days ahead', 'daily average, highest and lowest'],
    ['Check: does the prediction follow our equation?', 'The loss function is large when the prediction breaks the equation; training adjusts the network until the loss is as small as possible.\nloss = (dA − [ rm ε̄m sin θm − rm A + (2π/365) A cos θm/sin θm ] dt)² + (dεd − rd(ε̄d − εd) dt)² + (start − real start)² + λ (model − data)²\nOptional last part: compare with real 2022–2023 temperatures (2024 kept for testing; not used in the example).'],
    ['Example: MINN’s predictions for 2024 over the real temperature', '7 days ahead; this MINN was trained with the equation only (no real temperatures in its loss)']
  ], 0.6, 1.7, 5.7, 14, HEX.ink, HEX.pentext);
  // flow diagram
  const boxes = ['Input', 'Neural network', 'Output', 'Check: loss function'];
  const bx = 6.6, bw = 1.42, gap = 0.17;
  boxes.forEach((t, i) => {
    const x = bx + i * (bw + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: bw, h: 0.75, rectRadius: 0.08, fill: { color: i === 3 ? 'FCEEE8' : 'FFFFFF' }, line: { color: i === 3 ? HEX.pen : 'C9D2DB', width: 1.25 }, objectName: 'flow-' + i });
    s.addText(t, { x, y: 1.65, w: bw, h: 0.75, fontSize: 12, bold: true, color: HEX.ink, align: 'center', valign: 'middle', margin: 2, isTextBox: true });
    if (i < 3) s.addShape(pres.shapes.LINE, { x: x + bw + 0.02, y: 2.025, w: gap - 0.04, h: 0, line: { color: HEX.soft, width: 1.5, endArrowType: 'triangle' } });
  });
  s.addText('Example: Dhaka 2024, real temperature vs MINN prediction made 7 days earlier', { x: 6.6, y: 2.65, w: 6.3, h: 0.3, fontSize: 13, bold: true, color: HEX.ink, margin: 0, isTextBox: true });
  s.addChart(pres.charts.LINE, [
    { name: 'Real temperature', labels: D.d24, values: D.real24 },
    { name: 'MINN prediction (7 days ahead)', labels: D.d24, values: D.pred24 }],
    lineOpts({ x: 6.5, y: 2.95, w: 6.4, h: 3.95, chartColors: [HEX.grey, HEX.pen], lineSize: 1.5,
      valAxisMinVal: 12, valAxisMaxVal: 35, valAxisMajorUnit: 5, showLegend: true, legendPos: 'b', legendFontSize: 11, legendFontFace: '+mn-lt', legendColor: HEX.soft, objectName: 'chart-minn' }));
}

// ---------- Slide 5 ----------
{
  const s = pres.addSlide({ masterName: 'DARK' });
  s.addText('Where We Are and What’s Next', { placeholder: 'title' });
  const st = [
    ['✓', 'DONE', 'Temperature model', 'A model of Dhaka’s temperature with its random daily jumps', 'done'],
    ['✓', 'DONE', 'Fitted to Dhaka data', 'All its numbers come from 3 years of real temperatures', 'done'],
    ['✓', 'DONE', 'MINN for temperature', 'A neural network that predicts temperature and follows our equation', 'done'],
    ['4', 'NEXT', 'Mosquito model', 'How temperature changes the number of mosquitoes', 'next'],
    ['5', 'THEN', 'Both together', 'Join the temperature and mosquito models into one', 'next'],
    ['★', 'GOAL', 'Dengue risk', 'Predict dengue risk in Dhaka', 'goal']];
  const cw = 12.1 / 6, cy = 2.35, d = 1.0;
  for (let i = 0; i < 5; i++) {
    const x1 = 0.6 + cw * i + cw / 2 + d / 2, x2 = 0.6 + cw * (i + 1) + cw / 2 - d / 2;
    s.addShape(pres.shapes.LINE, { x: x1, y: cy + d / 2, w: x2 - x1, h: 0, line: { color: i < 2 ? HEX.green : '5B6E80', width: 3 } });
  }
  st.forEach(([ic, tag, h, p, kind], i) => {
    const cx = 0.6 + cw * i + cw / 2;
    s.addShape(pres.shapes.OVAL, { x: cx - d / 2, y: cy, w: d, h: d, fill: { color: kind === 'done' ? HEX.green : HEX.night }, line: { color: kind === 'done' ? HEX.green : kind === 'goal' ? HEX.peach : HEX.nink, width: 2.5 }, objectName: 'stage-' + i });
    s.addText(ic, { x: cx - d / 2, y: cy, w: d, h: d, fontSize: 30, bold: true, align: 'center', valign: 'middle', color: kind === 'done' ? HEX.night : kind === 'goal' ? HEX.peach : HEX.nink, margin: 0, isTextBox: true });
    s.addText(tag, { x: cx - cw / 2 + 0.05, y: cy + d + 0.15, w: cw - 0.1, h: 0.3, fontSize: 11, bold: true, charSpacing: 2, align: 'center', color: kind === 'done' ? HEX.green : HEX.peach, margin: 0, isTextBox: true });
    s.addText(h, { x: cx - cw / 2 + 0.05, y: cy + d + 0.45, w: cw - 0.1, h: 0.75, fontSize: 19, bold: true, fontFace: 'Arial', align: 'center', valign: 'top', color: HEX.nink, margin: 0, isTextBox: true });
    s.addText(p, { x: cx - cw / 2 + 0.1, y: cy + d + 1.2, w: cw - 0.2, h: 1.1, fontSize: 13, align: 'center', valign: 'top', color: HEX.nsoft, margin: 0, isTextBox: true });
  });
  s.addText('Thank you · Questions and suggestions welcome', { x: 0.6, y: 6.25, w: 12.1, h: 0.5, fontSize: 22, bold: true, fontFace: 'Arial', color: HEX.nink, margin: 0, isTextBox: true });
}

(async () => {
  await pres.writeFile({ fileName: 'Dhaka_temperature_talk.pptx' });
  await applyTheme('Dhaka_temperature_talk.pptx', THEME);
  console.log('written');
})();
