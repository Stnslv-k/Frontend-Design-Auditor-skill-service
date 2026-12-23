() => {
  const visible = el => {
    const rect = el.getBoundingClientRect();
    const style = getComputedStyle(el);
    return rect.width > 0 && rect.height > 0 && style.visibility === 'visible' && style.opacity !== '0';
  };
  const find = selector => Array.from(document.querySelectorAll(selector)).filter(visible);
  const title = find('h1')[0];
  const headings = find('h2,h3');
  const findings = [];
  const add = (topic, evidence, check) => findings.push({topic, evidence, check});
  const groups = new Map();
  for (const h of headings.slice(0,100)) {
    const card = h.parentElement;
    if (!card || !card.parentElement || !visible(card)) continue;
    const row = groups.get(card.parentElement) || new Map();
    row.set(card,h);
    groups.set(card.parentElement,row);
  }
  for (const row of groups.values()) {
    if (row.size < 3) continue;
    const cards = [...row.keys()];
    const widths = cards.map(c => c.getBoundingClientRect().width);
    if (Math.max(...widths) > Math.min(...widths)*1.05) continue;
    const emoji = [...row.values()].filter(h=>/^\p{Extended_Pictographic}/u.test(h.innerText.trim())).length;
    const actions = cards.filter(c=>c.querySelector('a[href],button')).length;
    if (emoji < 2 && actions < 3) continue;
    add('Repeated layout', cards.length+' equal-width sections near the first '+row.values().next().value.localName+
      ' in this group. '+emoji+' headings start with emoji. '+actions+' sections contain actions.',
      'Are these choices equally important? Keep a grid for peers. If one task leads, give it a distinct position and group secondary links below. Check the reading order on mobile.');
    break;
  }
  if (title) {
    const copy = title.innerText.trim();
    if (/\b(unlock (your|the)|elevate your|supercharge|revolutionize|empower your|next[- ]generation|seamless solutions)\b/i.test(copy))
      add('Headline', 'The H1 uses a common promotional phrase.',
          'Hide the logo. Can a visitor name the product and next step from the headline alone? If unclear, lead with the concrete task or outcome.');
    const area = title.closest('header,section') || title.parentElement;
    const gradient = [area,title,document.body,document.documentElement].some(el=>getComputedStyle(el).backgroundImage.includes('gradient('));
    if (gradient && getComputedStyle(title).textAlign==='center' && findings.length)
      add('Visual identity','A centered headline and gradient appear alongside other recurring patterns.',
          'Compare the hero with the actual product. Keep brand colors that serve a purpose. Test whether a product example or the primary action deserves more space.');
    const actions = find('main a[href],main button,form button,[role=main] a[href]').filter(el=>!el.closest('nav,footer'));
    if (actions.length && actions.every(el=>el.getBoundingClientRect().top>=innerHeight))
      add('Hierarchy','All detected main actions start below the first viewport.',
          'If the page is task-oriented, reduce introductory space or surface the main action earlier. Preserve context needed for a decision.');
  }
  return findings;
}
