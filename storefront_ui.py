"""Clean, tabbed storefront UI for the AgentX Anticipatory Commerce demo.

Four focused workspaces — Live counter, Scorecard, Dev ledger and Stockroom —
keep the browser demo calm while preserving every interaction and animation.
"""

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23A8471F'/%3E%3Ccircle cx='16' cy='16' r='7' fill='%23F4EADA'/%3E%3C/svg%3E">
<title>AgentX — The Shopkeeper's Counter</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Calistoga&family=Caveat:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --paper:        #FBF7F0;
    --paper-2:      #F3EADA;
    --card:         #FFFDF9;
    --card-warm:    #FFF8EA;
    --ink:          #2C2119;
    --ink-2:        #6E5B4B;
    --ink-3:        #7A6650;
    --line:         #E6D8C2;
    --line-strong:  #CDB793;
    --clay:         #A8471F;
    --clay-dark:    #7F3517;
    --rust:         #B55222;
    --olive:        #456F10;
    --olive-soft:   #EDF4DE;
    --emerald:      #047857;
    --emerald-soft: #E6F4ED;
    --amber:        #B45309;
    --amber-soft:   #FDF0CE;
    --rose:         #B91C1C;
    --rose-soft:    #FBE9E7;
    --font-display: 'Calistoga', Georgia, serif;
    --font-body:    'Inter', system-ui, -apple-system, sans-serif;
    --font-script:  'Caveat', cursive;
    --font-mono:    'JetBrains Mono', ui-monospace, monospace;
    --r-lg: 17px; --r-md: 12px; --r-sm: 9px;
    --shadow: 0 8px 24px rgba(88, 60, 30, 0.06);
    --ease: cubic-bezier(0.16, 1, 0.3, 1);
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    color: var(--ink);
    font-family: var(--font-body);
    font-size: 14px;
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    background:
      radial-gradient(720px 340px at 4% -6%, rgba(181, 82, 34, 0.09), transparent 62%),
      radial-gradient(680px 320px at 98% 0%, rgba(69, 111, 16, 0.08), transparent 62%),
      var(--paper);
  }
  button, input, select, textarea { font-family: inherit; color: inherit; }
  :focus-visible { outline: 3px solid var(--rust); outline-offset: 2px; border-radius: 8px; }
  ::selection { background: var(--amber-soft); color: var(--clay-dark); }
  [hidden] { display: none !important; }

  .shell { max-width: 1280px; margin: 0 auto; padding: 18px 20px 40px; }

  /* ── Header ─────────────────────────────────────────────────────────── */
  .app-header {
    display: flex; justify-content: space-between; align-items: center; gap: 16px;
    flex-wrap: wrap; padding: 11px 16px; margin-bottom: 12px;
    background: var(--card); border: 1px solid var(--line);
    border-radius: var(--r-lg); box-shadow: var(--shadow);
  }
  .brand { display: flex; align-items: center; gap: 12px; }
  .signboard { width: 46px; height: 46px; flex-shrink: 0; }
  .signboard svg { width: 100%; height: 100%; overflow: visible; }
  .sign-swing { transform-origin: 31px 3px; animation: signSwing 5s ease-in-out infinite; }
  .brand h1 {
    margin: 0; font-family: var(--font-display); font-weight: 400;
    font-size: 20px; letter-spacing: -0.02em; color: var(--clay-dark);
  }
  .brand-meta { margin: 1px 0 0; font-size: 12px; color: var(--ink-2); }
  .brand-meta b { color: var(--olive); font-weight: 600; }
  .header-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }

  .budget-box {
    display: inline-flex; align-items: center; gap: 4px; padding: 4px 5px 4px 11px;
    background: var(--paper-2); border: 1px solid var(--line); border-radius: 999px;
  }
  .budget-box > span {
    font-family: var(--font-mono); font-size: 10px; text-transform: uppercase;
    letter-spacing: 0.06em; color: var(--ink-2); font-weight: 700; margin-right: 3px;
  }
  .seg-btn {
    width: 27px; height: 27px; border: 0; border-radius: 50%; background: transparent;
    font-family: var(--font-mono); font-size: 12px; font-weight: 700; cursor: pointer;
    transition: transform 160ms var(--ease), background 160ms var(--ease);
  }
  .seg-btn:hover { background: #fff; transform: translateY(-2px); }
  .seg-btn.active { background: var(--clay); color: #fff; box-shadow: 0 2px 6px rgba(168,71,31,.3); }

  .btn {
    border: 1.5px solid var(--line-strong); background: var(--card);
    height: 36px; padding: 0 13px; border-radius: 10px;
    font-size: 12.5px; font-weight: 600; cursor: pointer;
    display: inline-flex; align-items: center; justify-content: center; gap: 7px;
    box-shadow: 0 2px 0 var(--line-strong);
    transition: transform 140ms var(--ease), box-shadow 140ms var(--ease), background 140ms var(--ease);
  }
  .btn:hover:not(:disabled) { background: var(--card-warm); transform: translateY(-1px); box-shadow: 0 3px 0 var(--line-strong); }
  .btn:active:not(:disabled) { transform: translateY(2px); box-shadow: 0 1px 0 var(--line-strong); }
  .btn:disabled { opacity: .45; cursor: not-allowed; box-shadow: none; }
  .btn.clay { background: var(--clay); border-color: var(--clay-dark); color: #fff; box-shadow: 0 2px 0 var(--clay-dark); }
  .btn.clay:hover:not(:disabled) { background: var(--rust); box-shadow: 0 3px 0 var(--clay-dark); }
  .btn.olive { background: var(--olive); border-color: #3F6212; color: #fff; box-shadow: 0 2px 0 #3F6212; }
  .btn.olive:hover:not(:disabled) { background: #3F6212; }
  .btn.recording { background: var(--rose); border-color: var(--rose); color: #fff; box-shadow: 0 2px 0 #7F1D1D; animation: recPulse 1.2s ease-in-out infinite; }

  .pill {
    display: inline-flex; align-items: center; gap: 5px; padding: 3px 9px;
    border-radius: 999px; font-family: var(--font-mono); font-size: 10px;
    font-weight: 600; border: 1px solid var(--line); background: var(--paper-2);
    color: var(--ink-2); white-space: nowrap;
  }
  .pill.ok { background: var(--emerald-soft); border-color: #A7D9C1; color: var(--emerald); }
  .pill.warn { background: var(--amber-soft); border-color: #EBD09A; color: var(--amber); }
  .pill.hot { background: var(--rose-soft); border-color: #F0C4C0; color: var(--rose); }

  /* ── Tabs ───────────────────────────────────────────────────────────── */
  .tabs {
    display: flex; gap: 4px; border-bottom: 1px solid var(--line);
    margin-bottom: 16px; overflow-x: auto; scrollbar-width: thin;
  }
  .tab-btn {
    border: 0; background: transparent; padding: 10px 14px;
    font-size: 13px; font-weight: 600; color: var(--ink-2); cursor: pointer;
    border-bottom: 3px solid transparent; display: inline-flex; align-items: center;
    gap: 8px; white-space: nowrap; border-radius: 10px 10px 0 0;
    transition: color 160ms var(--ease), background 160ms var(--ease);
  }
  .tab-btn:hover { color: var(--clay-dark); background: rgba(168,71,31,.05); }
  .tab-btn.active { color: var(--clay-dark); border-bottom-color: var(--clay); }
  .tab-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--line-strong); flex-shrink: 0; }
  .tab-btn.active .tab-dot { background: var(--olive); box-shadow: 0 0 0 3px var(--olive-soft); }

  /* ── Cards ──────────────────────────────────────────────────────────── */
  .card {
    background: var(--card); border: 1px solid var(--line); border-radius: var(--r-lg);
    padding: 17px 18px; box-shadow: var(--shadow);
  }
  .card-head {
    display: flex; justify-content: space-between; align-items: center;
    gap: 10px; flex-wrap: wrap; margin-bottom: 13px;
  }
  .card-title {
    font-family: var(--font-display); font-weight: 400; font-size: 17px;
    margin: 0; display: flex; align-items: center; gap: 9px; color: var(--clay-dark);
  }
  .card-title svg { flex-shrink: 0; }
  .hand-note { font-family: var(--font-script); font-size: 17px; color: var(--clay); }
  .muted { font-size: 12.5px; color: var(--ink-2); }

  .live-grid { display: grid; grid-template-columns: minmax(0, 1.28fr) minmax(300px, .72fr); gap: 14px; align-items: start; }
  .stack { display: flex; flex-direction: column; gap: 14px; }

  /* ── Composer ───────────────────────────────────────────────────────── */
  .preset-bar { display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 11px; }
  .preset-chip {
    border: 1px solid var(--line); background: var(--paper-2); color: var(--ink);
    padding: 5px 10px; border-radius: 999px; font-size: 12px; font-weight: 600;
    cursor: pointer; box-shadow: 0 2px 0 var(--line);
    transition: transform 150ms var(--ease), background 150ms var(--ease);
  }
  .preset-chip:hover { background: var(--amber-soft); transform: translateY(-2px); color: var(--clay-dark); }
  .query-wrap {
    background: #FFFDF8; border: 2px solid var(--line-strong); border-radius: var(--r-md);
    padding: 10px 13px; transition: border-color 180ms var(--ease), box-shadow 180ms var(--ease);
  }
  .query-wrap:focus-within { border-color: var(--olive); box-shadow: 0 0 0 4px rgba(69,111,16,.10); }
  .query-label { display: block; font-family: var(--font-script); font-size: 17px; color: var(--clay); margin-bottom: 2px; }
  .query-wrap textarea {
    width: 100%; min-height: 52px; border: 0; background: transparent; outline: none;
    resize: vertical; font-size: 14.5px; font-weight: 500; line-height: 1.5;
  }
  .toolbar { display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 11px; }
  .btn-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .input-sm, .select-sm {
    background: var(--paper-2); border: 1px solid var(--line-strong); border-radius: 9px;
    padding: 5px 9px; font-size: 12.5px; outline: none;
  }
  .input-sm:focus, .select-sm:focus { border-color: var(--olive); background: #fff; }

  .token-stream {
    margin-top: 13px; background: #FFFDF8; border: 1px solid var(--line-strong);
    border-radius: var(--r-md); padding: 11px 12px; min-height: 64px;
    display: flex; flex-wrap: wrap; gap: 7px; align-items: center;
  }
  .empty-note { font-family: var(--font-script); font-size: 18px; color: var(--ink-3); }
  .voice-status {
    display: none; margin-top: 11px; padding: 9px 12px; border-radius: var(--r-sm);
    font-size: 12.5px; line-height: 1.45; border: 1px solid var(--line);
    background: #FFFDF8; color: var(--ink-2);
  }
  .voice-status.show { display: block; }
  .voice-status.listening { background: var(--olive-soft); border-color: #C6D9A8; color: #3C5A0E; }
  .voice-status.heard { background: var(--amber-soft); border-color: #EBD09A; color: #7C4A00; }
  .voice-status.ok { background: var(--emerald-soft); border-color: #A7D9C1; color: var(--emerald); }
  .voice-status.error { background: var(--rose-soft); border-color: #E7B4AE; color: var(--rose); }
  .tok {
    position: relative; display: inline-flex; align-items: center; gap: 6px;
    padding: 4px 9px 4px 14px; border-radius: 6px; font-size: 12.5px; font-weight: 600;
    background: #fff; border: 1px solid var(--line); box-shadow: 0 2px 0 rgba(150,120,80,.14);
    animation: tagIn 380ms var(--ease) both; animation-delay: calc(var(--i, 0) * 32ms);
  }
  .tok::before {
    content: ""; position: absolute; left: 6px; top: 50%; width: 5px; height: 5px;
    margin-top: -2.5px; border-radius: 50%; background: var(--line-strong);
  }
  .tok .idx { font-family: var(--font-mono); font-size: 9px; color: var(--ink-3); }
  .tok.corr { background: var(--rose-soft); border-color: #E7B4AE; color: var(--rose); }
  .tok.commit {
    background: var(--emerald); border-color: #035F45; color: #fff; font-weight: 700;
    box-shadow: 0 2px 0 #035F45, 0 0 0 3px rgba(4,120,87,.15);
  }
  .tok.commit .idx { color: rgba(255,255,255,.8); }
  .tok.commit::after {
    content: "PICKED"; position: absolute; right: -8px; top: -10px; transform: rotate(-13deg);
    font-family: var(--font-mono); font-size: 8px; letter-spacing: .08em; background: var(--amber);
    color: #fff; padding: 2px 5px; border-radius: 3px;
    animation: stampIn 420ms cubic-bezier(.2,1.6,.4,1) both;
    animation-delay: calc(var(--i,0) * 32ms + 120ms);
  }

  /* ── Shelf ──────────────────────────────────────────────────────────── */
  .shelf-rail { position: relative; margin: 2px 0 11px; height: 62px; overflow: hidden; }
  .shelf-rail::after {
    content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 9px;
    border-radius: 5px; background: linear-gradient(180deg,#B98A55,#8B5E34);
    box-shadow: 0 3px 0 rgba(90,60,30,.16);
  }
  .walker {
    position: absolute; bottom: 6px; left: 0; width: 58px; height: 54px; z-index: 2;
    transition: transform 640ms var(--ease); will-change: transform;
  }
  .walker svg { width: 100%; height: 100%; }
  .walker .leg { animation: walk 620ms ease-in-out infinite; transform-origin: center top; }
  .walker .leg.b { animation-delay: 310ms; }
  .rail-note { position: absolute; right: 6px; bottom: 18px; font-family: var(--font-script); font-size: 16px; color: var(--clay); }
  .shelf-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 10px; }
  .prod-card {
    background: var(--card-warm); border: 1px solid var(--line); border-radius: var(--r-md);
    padding: 10px 11px; display: flex; flex-direction: column; gap: 6px;
    justify-content: space-between; position: relative; overflow: hidden;
    animation: cardIn 420ms var(--ease) both;
  }
  .prod-card.locked {
    grid-column: 1/-1; background: var(--emerald-soft); border: 1.5px solid var(--emerald);
    box-shadow: 0 0 0 3px rgba(4,120,87,.09);
  }
  .prod-card.locked::before {
    content: "SELECTED"; position: absolute; top: 9px; right: -28px; transform: rotate(38deg);
    background: var(--emerald); color: #fff; font-family: var(--font-mono); font-size: 8px;
    font-weight: 700; letter-spacing: .12em; padding: 4px 32px; z-index: 3;
  }
  .prod-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .prod-id {
    font-family: var(--font-mono); font-size: 10px; font-weight: 700; color: var(--clay-dark);
    background: #fff; border: 1px solid var(--line); padding: 2px 6px; border-radius: 6px;
  }
  .prod-price { font-family: var(--font-mono); font-size: 13.5px; font-weight: 700; }
  .prod-name { font-family: var(--font-display); font-size: 13px; line-height: 1.25; margin: 2px 0; }
  .prod-desc { font-size: 11.5px; color: var(--ink-2); }
  .prod-tags { display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }
  .swatch {
    width: 10px; height: 10px; border-radius: 50%; border: 1px solid rgba(44,33,25,.3);
    flex-shrink: 0; display: inline-block; vertical-align: -1px; margin-right: 4px;
  }

  /* ── Notepad and gate ───────────────────────────────────────────────── */
  .slots-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 9px; }
  .slot {
    background: var(--paper-2); border: 1px solid var(--line); border-radius: var(--r-md);
    padding: 9px 11px; transition: background 220ms var(--ease), border-color 220ms var(--ease), transform 220ms var(--ease);
  }
  .slot.filled { background: var(--olive-soft); border-color: #BFD69A; }
  .slot.changed { background: var(--rose-soft); border-color: #E7B4AE; animation: nudge 380ms var(--ease); }
  .slot-k {
    font-family: var(--font-mono); font-size: 9.5px; text-transform: uppercase;
    letter-spacing: .06em; color: var(--ink-3); font-weight: 700;
  }
  .slot-v { font-family: var(--font-display); font-size: 14px; margin-top: 3px; min-height: 21px; display: flex; align-items: center; gap: 6px; }

  .gate-row { display: grid; grid-template-columns: 140px 1fr; gap: 12px; align-items: center; }
  .gauge-wrap { position: relative; width: 140px; height: 88px; display: grid; place-items: center; }
  .gauge-medal {
    position: absolute; inset: 5px 10px 0; border-radius: 999px;
    background: radial-gradient(circle at 50% 30%, #FFF6DF, #E9D6AE);
    border: 2px solid #C9A962; box-shadow: inset 0 2px 6px rgba(255,255,255,.8), 0 3px 8px rgba(120,90,40,.13);
  }
  .gauge-wrap svg { position: relative; z-index: 1; }
  .gauge-center { position: absolute; bottom: 6px; z-index: 2; text-align: center; }
  .gauge-num { font-family: var(--font-display); font-size: 22px; line-height: 1; color: var(--clay-dark); }
  .gauge-lbl { font-family: var(--font-mono); font-size: 8.5px; letter-spacing: .08em; color: var(--ink-3); margin-top: 2px; }
  .checks-list { display: flex; flex-direction: column; gap: 6px; }
  .chk {
    display: flex; align-items: center; justify-content: space-between; font-size: 12px;
    padding: 5px 9px; border-radius: 8px; background: var(--paper-2); border: 1px solid var(--line);
  }
  .chk .mark { font-family: var(--font-mono); font-size: 9.5px; font-weight: 700; }
  .chk.ok { background: var(--olive-soft); border-color: #BFD69A; color: #3F6212; font-weight: 600; }
  .chk.warn { background: var(--amber-soft); border-color: #EBD09A; color: var(--amber); font-weight: 600; }
  .decision-box {
    margin-top: 11px; padding: 10px 12px; border-radius: var(--r-md);
    background: var(--paper-2); border: 1px solid var(--line); font-size: 12.5px;
    display: flex; align-items: center; gap: 9px; min-height: 48px;
  }
  .decision-box.committed { background: var(--emerald-soft); border: 1.5px solid var(--emerald); color: var(--emerald); font-weight: 600; }
  .decision-box svg { flex-shrink: 0; }

  /* ── Scorecard ──────────────────────────────────────────────────────── */
  .score-intro { display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 12px; }
  .score-intro h2 { font-family: var(--font-display); font-weight: 400; font-size: 20px; margin: 0; color: var(--clay-dark); }
  .kpi-strip { display: grid; grid-template-columns: repeat(5, minmax(0,1fr)); gap: 12px; margin-bottom: 14px; }
  .kpi {
    position: relative; background: var(--card); border: 1px solid var(--line);
    border-radius: var(--r-md); padding: 12px 14px; box-shadow: var(--shadow); overflow: hidden;
  }
  .kpi::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 4px; background: var(--olive); }
  .kpi.amber::before { background: var(--rust); }
  .kpi-label {
    font-family: var(--font-mono); font-size: 9.5px; text-transform: uppercase;
    letter-spacing: .06em; color: var(--ink-3); font-weight: 700;
  }
  .kpi-val { font-family: var(--font-display); font-size: 24px; line-height: 1.1; margin: 4px 0 2px; color: var(--clay-dark); }
  .kpi-sub { font-size: 11px; color: var(--ink-2); }

  .tag-bars { display: flex; flex-direction: column; gap: 12px; }
  .bar-item { display: flex; flex-direction: column; gap: 5px; }
  .bar-meta { display: flex; justify-content: space-between; gap: 8px; font-size: 12px; font-weight: 600; flex-wrap: wrap; }
  .bar-track { height: 11px; background: var(--paper-2); border: 1px solid var(--line); border-radius: 999px; overflow: hidden; position: relative; }
  .bar-agent { height: 100%; background: linear-gradient(90deg,var(--olive),#84A93B); border-radius: 999px; transition: width 500ms var(--ease); }
  .bar-base-tick { position: absolute; top: -2px; bottom: -2px; width: 3px; background: var(--rust); border-radius: 2px; }

  /* ── Tables ─────────────────────────────────────────────────────────── */
  .filter-bar { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .table-scroll { max-height: 520px; overflow: auto; border: 1px solid var(--line); border-radius: var(--r-md); }
  .table-scroll.short { max-height: 300px; }
  table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--line); }
  th {
    position: sticky; top: 0; background: var(--paper-2); font-family: var(--font-mono);
    font-size: 9.5px; text-transform: uppercase; color: var(--ink-2); z-index: 1;
  }
  tr.row-click { cursor: pointer; transition: background 160ms var(--ease); }
  tr.row-click:hover { background: var(--amber-soft); }

  .footer { margin-top: 16px; text-align: center; font-family: var(--font-script); font-size: 17px; color: var(--ink-3); }

  /* ── Motion ─────────────────────────────────────────────────────────── */
  @keyframes signSwing { 0%,100%{transform:rotate(-3deg)} 50%{transform:rotate(3deg)} }
  @keyframes recPulse { 0%,100%{box-shadow:0 2px 0 #7F1D1D} 50%{box-shadow:0 2px 0 #7F1D1D,0 0 0 6px rgba(185,28,28,.16)} }
  @keyframes tagIn { from{opacity:0;transform:translateY(8px) rotate(-5deg)} to{opacity:1;transform:translateY(0) rotate(0)} }
  @keyframes stampIn { from{opacity:0;transform:rotate(-30deg) scale(1.7)} to{opacity:1;transform:rotate(-13deg) scale(1)} }
  @keyframes cardIn { from{opacity:0;transform:translateY(8px)} to{opacity:1;transform:translateY(0)} }
  @keyframes nudge { 0%,100%{transform:translateX(0)} 35%{transform:translateX(3px)} 70%{transform:translateX(-2px)} }
  @keyframes walk { 0%,100%{transform:rotate(0)} 50%{transform:rotate(14deg)} }

  @media (max-width: 1100px) {
    .live-grid { grid-template-columns: 1fr; }
    .kpi-strip { grid-template-columns: repeat(2, minmax(0,1fr)); }
  }
  @media (max-width: 640px) {
    .shell { padding: 12px 12px 32px; }
    .app-header { align-items: flex-start; }
    .header-actions { width: 100%; justify-content: space-between; }
    .tab-btn { padding: 9px 10px; font-size: 12px; }
    .kpi-strip, .slots-grid, .shelf-grid { grid-template-columns: 1fr 1fr; }
    .gate-row { grid-template-columns: 1fr; justify-items: center; }
    .btn { padding: 0 10px; }
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
  }
</style>
</head>
<body>
<div class="shell">

  <header class="app-header">
    <div class="brand">
      <div class="signboard" aria-hidden="true">
        <svg viewBox="0 0 62 62">
          <line x1="31" y1="0" x2="31" y2="12" stroke="#8B5E34" stroke-width="2"/>
          <g class="sign-swing">
            <rect x="6" y="11" width="50" height="36" rx="7" fill="#A8471F" stroke="#7F3517" stroke-width="2"/>
            <rect x="10" y="15" width="42" height="28" rx="4" fill="none" stroke="#F3D9A8" stroke-width="1.2" stroke-dasharray="3 3"/>
            <text x="31" y="33" text-anchor="middle" font-family="Calistoga,serif" font-size="13" fill="#FFF6E6">AGENTX</text>
            <text x="31" y="41" text-anchor="middle" font-family="Caveat,cursive" font-size="11" fill="#F3D9A8">the shopkeeper</text>
          </g>
        </svg>
      </div>
      <div>
        <h1>AgentX — The Shopkeeper's Counter</h1>
        <p class="brand-meta">Techfest IIT Bombay 2026–27 · <b>1,074 SKUs</b> · 300 dev queries · zero external API cost</p>
      </div>
    </div>
    <div class="header-actions">
      <div class="budget-box" role="group" aria-label="Search budget per request">
        <span>Search budget</span>
        <button class="seg-btn" data-ms="1" onclick="setBudget(1)" aria-label="1 search">1</button>
        <button class="seg-btn" data-ms="2" onclick="setBudget(2)" aria-label="2 searches">2</button>
        <button class="seg-btn" data-ms="3" onclick="setBudget(3)" aria-label="3 searches">3</button>
        <button class="seg-btn active" data-ms="4" onclick="setBudget(4)" aria-label="4 searches">4</button>
      </div>
      <button class="btn clay" id="rebenchBtn" onclick="loadBenchmark(true)">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" aria-hidden="true"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>
        Re-run 300 eval
      </button>
    </div>
  </header>

  <nav class="tabs" role="tablist" aria-label="Demo workspaces">
    <button class="tab-btn active" id="tabbtn-live" data-tab="live" role="tab" aria-selected="true" aria-controls="tab-live" tabindex="0"><span class="tab-dot"></span>Live counter</button>
    <button class="tab-btn" id="tabbtn-score" data-tab="score" role="tab" aria-selected="false" aria-controls="tab-score" tabindex="-1"><span class="tab-dot"></span>Scorecard</button>
    <button class="tab-btn" id="tabbtn-dev" data-tab="dev" role="tab" aria-selected="false" aria-controls="tab-dev" tabindex="-1"><span class="tab-dot"></span>Dev ledger</button>
    <button class="tab-btn" id="tabbtn-catalogue" data-tab="catalogue" role="tab" aria-selected="false" aria-controls="tab-catalogue" tabindex="-1"><span class="tab-dot"></span>Stockroom</button>
  </nav>

  <!-- ── Live counter ─────────────────────────────────────────────────── -->
  <section class="tab-panel" id="tab-live" role="tabpanel" aria-labelledby="tabbtn-live">
    <div class="live-grid">
      <div class="stack">
        <section class="card">
          <div class="card-head">
            <h2 class="card-title">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--clay)" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
              The shopper's request
            </h2>
            <span class="hand-note">read it word by word ↘</span>
          </div>
          <div class="preset-bar">
            <button class="preset-chip" onclick="usePreset('plain')">Plain order</button>
            <button class="preset-chip" onclick="usePreset('correction')">Changed my mind</button>
            <button class="preset-chip" onclick="usePreset('late')">One more thing…</button>
            <button class="preset-chip" onclick="usePreset('hinglish')">Hinglish</button>
            <button class="preset-chip" onclick="loadRandomSample()">Random from dev set</button>
          </div>
          <div class="query-wrap">
            <label class="query-label" for="queryInput">what do they say next?</label>
            <textarea id="queryInput" rows="2" aria-label="Shopper request">show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding</textarea>
          </div>
          <div class="toolbar">
            <div class="btn-row">
              <button class="btn olive" onclick="startReplay()">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><polygon points="5 3 19 12 5 21 5 3"/></svg>
                Stream word-by-word
              </button>
              <button class="btn" id="pauseBtn" onclick="togglePause()" disabled>Pause</button>
              <button class="btn" id="stepBtn" onclick="stepOne()" disabled>Step +1</button>
              <button class="btn" id="voiceBtn" onclick="toggleVoice()">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/></svg>
                <span id="voiceLbl">Voice input (en-IN)</span>
              </button>
            </div>
            <label class="pill" style="cursor:pointer"><input type="checkbox" id="liveTyping" checked style="margin-right:4px;"> As-you-type</label>
            <select id="speedSelect" class="select-sm" aria-label="Replay speed">
              <option value="360">Slow</option><option value="220" selected>Normal</option><option value="90">Fast</option>
            </select>
            <span class="pill" id="wordCounter">0 words</span>
          </div>
          <div id="voiceStatus" class="voice-status" role="status" aria-live="polite"></div>
          <div id="tokenStream" class="token-stream" aria-live="off">
            <span class="empty-note">words land here like price tags…</span>
          </div>
        </section>

        <section class="card">
          <div class="card-head">
            <h2 class="card-title">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>
              Walking to the shelf
            </h2>
            <span id="shelfCountBadge" class="pill" role="status" aria-atomic="true">1,074 SKUs</span>
          </div>
          <div class="shelf-rail" aria-hidden="true">
            <div class="walker" id="shopkeeperWalker">
              <svg viewBox="0 0 62 58">
                <ellipse cx="31" cy="56" rx="18" ry="3" fill="rgba(90,60,30,.15)"/>
                <g class="leg"><rect x="24" y="42" width="5" height="13" rx="2" fill="#4A3B2F"/></g>
                <g class="leg b"><rect x="33" y="42" width="5" height="13" rx="2" fill="#4A3B2F"/></g>
                <path d="M18 42 q2 -20 13 -20 q11 0 13 20 z" fill="#F4EADA" stroke="#7F3517" stroke-width="1.6"/>
                <path d="M25 27 h12 l-2 12 h-8z" fill="#E5D4B8"/>
                <circle cx="31" cy="18" r="10" fill="#F3CBA4" stroke="#7F3517" stroke-width="1.6"/>
                <path d="M20 15 q11 -12 22 0 l2 -3 q-13 -11 -26 0z" fill="#456F10"/>
                <circle cx="27.5" cy="18" r="1.3" fill="#2C2119"/><circle cx="34.5" cy="18" r="1.3" fill="#2C2119"/>
                <path d="M27 23 q4 3 8 0" fill="none" stroke="#7F3517" stroke-width="1.3" stroke-linecap="round"/>
                <path d="M19 36 q-8 2 -9 9" fill="none" stroke="#7F3517" stroke-width="2" stroke-linecap="round"/>
                <path d="M43 36 q8 2 9 9" fill="none" stroke="#7F3517" stroke-width="2" stroke-linecap="round"/>
              </svg>
            </div>
            <span class="rail-note">narrowing the aisle…</span>
          </div>
          <div id="shelfGrid" class="shelf-grid"></div>
        </section>
      </div>

      <div class="stack">
        <section class="card">
          <div class="card-head">
            <h2 class="card-title">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--olive)" stroke-width="2.2" aria-hidden="true"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/></svg>
              The notepad
            </h2>
            <span id="searchUsedPill" class="pill warn">0 / 4 searches</span>
          </div>
          <div class="slots-grid">
            <div class="slot" id="slot-category"><div class="slot-k">Category</div><div class="slot-v" id="v-category">&mdash;</div></div>
            <div class="slot" id="slot-colour"><div class="slot-k">Colour</div><div class="slot-v" id="v-colour">&mdash;</div></div>
            <div class="slot" id="slot-size"><div class="slot-k">Size</div><div class="slot-v" id="v-size">&mdash;</div></div>
            <div class="slot" id="slot-brand"><div class="slot-k">Brand</div><div class="slot-v" id="v-brand">&mdash;</div></div>
            <div class="slot" id="slot-max_price"><div class="slot-k">Max price</div><div class="slot-v" id="v-max_price">&mdash;</div></div>
            <div class="slot" id="slot-mode"><div class="slot-k">Parser mode</div><div class="slot-v" id="v-mode">Idle</div></div>
          </div>
        </section>

        <section class="card">
          <div class="card-head">
            <h2 class="card-title">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              The commit gate
            </h2>
            <span class="pill" id="threshPill">Threshold 0.85</span>
          </div>
          <div class="gate-row">
            <div class="gauge-wrap">
              <div class="gauge-medal" aria-hidden="true"></div>
              <svg width="140" height="86" viewBox="0 0 150 92" aria-hidden="true">
                <path d="M 16 78 A 59 59 0 0 1 134 78" fill="none" stroke="#E5D4B8" stroke-width="11" stroke-linecap="round"/>
                <path id="gaugeArc" d="M 16 78 A 59 59 0 0 1 134 78" fill="none" stroke="#456F10" stroke-width="11" stroke-linecap="round" stroke-dasharray="185.35" stroke-dashoffset="185.35"/>
                <circle cx="127" cy="52" r="4" fill="#A8471F" stroke="#FFFCF6" stroke-width="1.5"/>
              </svg>
              <div class="gauge-center"><div class="gauge-num" id="confNum">0.00</div><div class="gauge-lbl">CONFIDENCE</div></div>
            </div>
            <div class="checks-list">
              <div class="chk" id="chk-unique"><span>Catalogue unique (1 SKU)</span><span class="mark" id="chk-unique-v">No</span></div>
              <div class="chk ok" id="chk-corr"><span>No active correction</span><span class="mark" id="chk-corr-v">OK</span></div>
              <div class="chk ok" id="chk-tail"><span>Phrase complete</span><span class="mark" id="chk-tail-v">OK</span></div>
              <div class="chk" id="chk-close"><span>Closure cue observed</span><span class="mark" id="chk-close-v">Wait</span></div>
            </div>
          </div>
          <div id="decisionBox" class="decision-box" role="status" aria-atomic="true">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            <span>Waiting for the shopper…</span>
          </div>
        </section>
      </div>
    </div>
  </section>

  <!-- ── Scorecard ────────────────────────────────────────────────────── -->
  <section class="tab-panel" id="tab-score" role="tabpanel" aria-labelledby="tabbtn-score" hidden>
    <div class="score-intro">
      <h2>Measured on 300 dev requests</h2>
      <span class="pill ok">Baseline vs AgentX · max score 49.8</span>
    </div>
    <div class="kpi-strip" aria-label="Benchmark performance summary">
      <div class="kpi">
        <div class="kpi-label">Official score</div><div class="kpi-val" id="k-score">&mdash;</div>
        <div class="kpi-sub" id="k-score-sub">Baseline: 20.0</div>
      </div>
      <div class="kpi">
        <div class="kpi-label">Final accuracy</div><div class="kpi-val" id="k-acc">&mdash;</div>
        <div class="kpi-sub" id="k-acc-sub">Baseline: 52.7%</div>
      </div>
      <div class="kpi amber">
        <div class="kpi-label">Wrong commits</div><div class="kpi-val" id="k-wrong" style="color:var(--emerald)">&mdash;</div>
        <div class="kpi-sub">Target 0 &middot; &minus;1.0 each</div>
      </div>
      <div class="kpi amber">
        <div class="kpi-label">Earliness saved</div><div class="kpi-val" id="k-early">&mdash;</div>
        <div class="kpi-sub" id="k-early-sub">Oracle ceiling: 16.3%</div>
      </div>
      <div class="kpi">
        <div class="kpi-label">Searches / req</div><div class="kpi-val" id="k-search">&mdash;</div>
        <div class="kpi-sub" id="k-search-sub">Baseline: 1.53 (0.53 wasted)</div>
      </div>
    </div>
    <div class="card">
      <div class="card-head">
        <h2 class="card-title">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--olive)" stroke-width="2.2" aria-hidden="true"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
          Score by query type
        </h2>
        <span class="muted">Green bar = AgentX · red tick = baseline</span>
      </div>
      <div id="tagBars" class="tag-bars"><div class="muted">Tallying the shelves…</div></div>
    </div>
  </section>

  <!-- ── Dev ledger ───────────────────────────────────────────────────── -->
  <section class="tab-panel" id="tab-dev" role="tabpanel" aria-labelledby="tabbtn-dev" hidden>
    <div class="card">
      <div class="card-head">
        <h2 class="card-title">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          Dev set ledger (300 requests)
        </h2>
        <div class="filter-bar">
          <input type="text" id="reqSearch" class="input-sm" placeholder="Filter text or ID…" oninput="renderReqTable()" style="width:160px;" aria-label="Filter requests">
          <select id="reqTag" class="select-sm" onchange="renderReqTable()" aria-label="Filter by tag">
            <option value="all">All tags (300)</option><option value="plain">plain</option>
            <option value="correction">correction</option><option value="late_constraint">late_constraint</option>
            <option value="code_mixed">code_mixed</option>
          </select>
        </div>
      </div>
      <p class="muted" style="margin:0 0 10px;">Click any row to replay that request in the Live counter tab.</p>
      <div class="table-scroll">
        <table>
          <thead><tr><th>ID</th><th>Tags</th><th>Early</th><th>Searches</th><th>Score</th><th>Request (click to replay)</th></tr></thead>
          <tbody id="reqTableBody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- ── Stockroom ────────────────────────────────────────────────────── -->
  <section class="tab-panel" id="tab-catalogue" role="tabpanel" aria-labelledby="tabbtn-catalogue" hidden>
    <div class="card">
      <div class="card-head">
        <h2 class="card-title">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--clay)" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
          The stockroom (1,074 products)
        </h2>
        <div class="filter-bar">
          <select id="catCategory" class="select-sm" onchange="loadCatalogue()" aria-label="Category"><option value="">All categories</option></select>
          <select id="catBrand" class="select-sm" onchange="loadCatalogue()" aria-label="Brand"><option value="">All brands</option></select>
          <select id="catColour" class="select-sm" onchange="loadCatalogue()" aria-label="Colour"><option value="">All colours</option></select>
          <input type="number" id="catMaxPrice" class="input-sm" placeholder="Max ₹" onchange="loadCatalogue()" style="width:100px;" aria-label="Max price">
          <span class="pill" id="catCountPill">Loading…</span>
        </div>
      </div>
      <div class="table-scroll short">
        <table>
          <thead><tr><th>ID</th><th>Title</th><th>Brand</th><th>Category</th><th>Colour</th><th>Size</th><th>Price</th></tr></thead>
          <tbody id="catTableBody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <div class="footer">made with paper, ink and a little anticipation · AgentX PS1</div>
</div>

<script>

const PRESETS = {
  plain: "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have it",
  correction: "show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding",
  late: "can you find me navy trackpants within 2k, Zentrail brand, one more thing, large for office",
  hinglish: "bhaiya, dikhao Strydo hoodie in navy, nahi, in olive green, size M below 1.5k dikhao na"
};
const COLOUR_HEX = {
  beige:'#E5D3B3', black:'#18181B', blue:'#2563EB', brown:'#78350F', gold:'#EAB308',
  green:'#059669', grey:'#64748B', maroon:'#881337', navy:'#1E3A8A', olive:'#4D7C0F',
  pink:'#EC4899', red:'#DC2626', silver:'#CBD5E1', tan:'#D2B48C', white:'#FFFFFF', yellow:'#FACC15'
};

let maxSearches = 4;
let replayData = null, replayIdx = 0, replayTimer = null, paused = false;
let committedAt = null, prevSlots = {}, liveTimer = null, benchData = null;
let voiceRec = null, voiceMediaRecorder = null, voiceChunks = [];

function setBudget(n) {
  maxSearches = n;
  document.querySelectorAll('.seg-btn').forEach(b => b.classList.toggle('active', Number(b.dataset.ms) === n));
  runLiveOnce();
  loadBenchmark(true);
}
function usePreset(k) { document.getElementById('queryInput').value = PRESETS[k]; startReplay(); }
async function loadRandomSample() {
  const d = await (await fetch('/api/dev-sample')).json();
  document.getElementById('queryInput').value = d.text;
  startReplay();
}
document.getElementById('queryInput').addEventListener('input', () => {
  if (!document.getElementById('liveTyping').checked) return;
  clearTimeout(liveTimer);
  liveTimer = setTimeout(runLiveOnce, 85);
});
async function runLiveOnce() {
  stopTimer();
  document.getElementById('pauseBtn').disabled = true;
  document.getElementById('stepBtn').disabled = true;
  const text = document.getElementById('queryInput').value.trim();
  if (!text) { resetWorkbench(); return; }
  const data = await (await fetch(`/api/simulate?text=${encodeURIComponent(text)}&max_searches=${maxSearches}&shelf=1`)).json();
  resetWorkbench();
  replayData = data;
  for (let i = 0; i < data.steps.length; i++) renderStep(data.steps[i], i, data.steps.length);
  finalizeReplayIfNeeded();
}
function stopTimer() { if (replayTimer) { clearInterval(replayTimer); replayTimer = null; } }
function resetWorkbench() {
  committedAt = null; prevSlots = {};
  document.getElementById('tokenStream').innerHTML = '<span class="empty-note">words land here like price tags…</span>';
  document.getElementById('shopkeeperWalker').style.transform = 'translateX(0px)';
  for (const k of ['category','colour','size','brand','max_price']) {
    document.getElementById('v-' + k).innerHTML = '&mdash;';
    document.getElementById('slot-' + k).className = 'slot';
  }
  document.getElementById('v-mode').textContent = 'Idle';
  document.getElementById('slot-mode').className = 'slot';
  document.getElementById('searchUsedPill').textContent = `0 / ${maxSearches} searches`;
  document.getElementById('wordCounter').textContent = '0 words';
  setGauge(0);
  setCheck('unique', false, 'No');
  setCheck('corr', true, 'OK');
  setCheck('tail', true, 'OK');
  setCheck('close', false, 'Wait');
  document.getElementById('shelfCountBadge').textContent = '1,074 SKUs';
  document.getElementById('shelfCountBadge').className = 'pill';
  document.getElementById('shelfGrid').innerHTML = '';
  const box = document.getElementById('decisionBox');
  box.className = 'decision-box';
  box.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg><span>Waiting for the shopper…</span>';
}
function setGauge(conf) {
  const maxLen = 185.35;
  const arc = document.getElementById('gaugeArc');
  arc.style.strokeDashoffset = (maxLen * (1 - Math.max(0, Math.min(1, conf)))).toFixed(2);
  arc.style.stroke = conf >= 0.85 ? '#047857' : '#A8471F';
  document.getElementById('confNum').textContent = conf.toFixed(2);
}
function setCheck(name, ok, label, warn=false) {
  const el = document.getElementById('chk-' + name);
  const v = document.getElementById('chk-' + name + '-v');
  el.className = 'chk ' + (warn ? 'warn' : (ok ? 'ok' : ''));
  v.textContent = label;
}
function renderStep(step, idx, total) {
  const stage = document.getElementById('tokenStream');
  if (idx === 0) stage.innerHTML = '';
  const span = document.createElement('span');
  span.className = 'tok' + (step.commit ? ' commit' : (step.pending_correction ? ' corr' : ''));
  span.style.setProperty('--i', idx);
  span.innerHTML = `<span class="idx">#${idx + 1}</span>${escapeHtml(step.word)}`;
  stage.appendChild(span);
  stage.scrollLeft = stage.scrollWidth;

  document.getElementById('wordCounter').textContent = `${idx + 1} / ${total} words`;
  document.getElementById('searchUsedPill').textContent = `${step.searches} / ${maxSearches} searches`;
  const walker = document.getElementById('shopkeeperWalker');
  walker.style.transform = `translateX(${Math.round((idx + 1) / total * 190)}px)`;

  for (const k of ['category','colour','size','brand','max_price']) {
    const val = step.filters[k];
    const el = document.getElementById('v-' + k);
    const box = document.getElementById('slot-' + k);
    const overwritten = prevSlots[k] !== undefined && prevSlots[k] !== null && prevSlots[k] !== val && val !== null;
    if (k === 'colour' && val) {
      el.innerHTML = `<span class="swatch" style="background:${COLOUR_HEX[val] || '#94A3B8'}"></span>${escapeHtml(val)}`;
    } else if (k === 'max_price' && val) {
      el.textContent = `₹${Number(val).toLocaleString('en-IN')}`;
    } else { el.textContent = val ?? '—'; }
    box.className = 'slot' + (val ? (overwritten ? ' changed' : ' filled') : '');
    prevSlots[k] = val;
  }
  const modeEl = document.getElementById('v-mode');
  const modeSlot = document.getElementById('slot-mode');
  if (step.commit) { modeEl.textContent = 'Stamped!'; modeSlot.className = 'slot filled'; }
  else if (step.pending_correction) { modeEl.textContent = 'Correction!'; modeSlot.className = 'slot changed'; }
  else if (step.closing_tail) { modeEl.textContent = 'Closing cue'; modeSlot.className = 'slot filled'; }
  else { modeEl.textContent = 'Listening'; modeSlot.className = 'slot'; }

  setGauge(step.confidence);
  setCheck('unique', step.candidate_total === 1, step.candidate_total === 1 ? '1 SKU' : `${step.candidate_total} SKUs`);
  setCheck('corr', !step.pending_correction, step.pending_correction ? 'ACTIVE' : 'OK', step.pending_correction);
  setCheck('tail', !step.incomplete_tail, step.incomplete_tail ? 'PARTIAL' : 'OK', step.incomplete_tail);
  setCheck('close', step.closing_tail, step.closing_tail ? 'Seen' : 'Wait');

  if (step.commit && committedAt === null) committedAt = idx + 1;
  const box = document.getElementById('decisionBox');
  if (committedAt !== null) {
    const saved = total - committedAt;
    box.className = 'decision-box committed';
    box.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg><div><strong>Stamped at word ${committedAt}/${total}</strong> &middot; ${saved} word${saved === 1 ? '' : 's'} early &rarr; <span style="font-family:var(--font-mono)">${escapeHtml(step.commit || replayData?.final_id || '')}</span></div>`;
  } else {
    box.className = 'decision-box';
    box.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--rust)" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg><span>Word ${idx + 1}/${total}: holding the stamp until the shelves narrow.</span>`;
  }
  renderShelf(step.candidates || [], step.candidate_total, committedAt !== null);
}
function renderShelf(cands, totalCount, locked) {
  const b = document.getElementById('shelfCountBadge');
  b.textContent = totalCount === 1 ? '1 exact match' : `${Number(totalCount).toLocaleString('en-IN')} matching SKUs`;
  b.className = 'pill ' + (totalCount === 1 ? 'ok' : 'warn');
  const grid = document.getElementById('shelfGrid');
  if (!cands.length) {
    grid.innerHTML = '<div style="font-size:12.5px;color:var(--ink-2);grid-column:1/-1;">No SKU matches yet — finish() will relax the filters if needed.</div>';
    return;
  }
  grid.innerHTML = cands.map((p, i) => `
    <div class="prod-card ${locked && i === 0 ? 'locked' : ''}" style="animation-delay:${i * 45}ms">
      <div>
        <div class="prod-top"><span class="prod-id">${escapeHtml(p.product_id)}</span><span class="prod-price">₹${Number(p.price).toLocaleString('en-IN')}</span></div>
        <div class="prod-name">${escapeHtml(p.title)}</div>
        <div class="prod-desc">${escapeHtml(p.description)}</div>
      </div>
      <div class="prod-tags">
        <span class="pill">${escapeHtml(p.brand)}</span>
        <span class="pill">${escapeHtml(p.category)}</span>
        <span class="pill"><span class="swatch" style="background:${COLOUR_HEX[p.colour] || '#94A3B8'}"></span>${escapeHtml(p.colour)}</span>
        ${p.size ? `<span class="pill warn">Size ${escapeHtml(p.size)}</span>` : ''}
      </div>
    </div>`).join('');
}
function finalizeReplayIfNeeded() {
  if (committedAt === null && replayData && replayData.final_product) {
    const box = document.getElementById('decisionBox');
    box.className = 'decision-box committed';
    box.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg><div><strong>Resolved safely at finish()</strong> &rarr; <span style="font-family:var(--font-mono)">${escapeHtml(replayData.final_id)}</span> (${replayData.total_searches} search${replayData.total_searches === 1 ? '' : 'es'})</div>`;
    renderShelf([replayData.final_product], 1, true);
  }
}
async function startReplay() {
  stopTimer();
  const text = document.getElementById('queryInput').value.trim();
  if (!text) return;
  const speed = Number(document.getElementById('speedSelect').value) || 220;
  resetWorkbench();
  replayData = await (await fetch(`/api/simulate?text=${encodeURIComponent(text)}&max_searches=${maxSearches}&shelf=1`)).json();
  replayIdx = 0; paused = false;
  document.getElementById('pauseBtn').disabled = false;
  document.getElementById('pauseBtn').textContent = 'Pause';
  document.getElementById('stepBtn').disabled = false;
  const tick = () => {
    if (replayIdx >= replayData.steps.length) {
      stopTimer();
      document.getElementById('pauseBtn').disabled = true;
      document.getElementById('stepBtn').disabled = true;
      finalizeReplayIfNeeded();
      return;
    }
    renderStep(replayData.steps[replayIdx], replayIdx, replayData.steps.length);
    replayIdx++;
  };
  tick();
  replayTimer = setInterval(() => { if (!paused) tick(); }, speed);
}
function togglePause() {
  paused = !paused;
  document.getElementById('pauseBtn').textContent = paused ? 'Resume' : 'Pause';
}
function stepOne() {
  if (!replayData || replayIdx >= replayData.steps.length) return;
  paused = true;
  document.getElementById('pauseBtn').textContent = 'Resume';
  renderStep(replayData.steps[replayIdx], replayIdx, replayData.steps.length);
  replayIdx++;
  if (replayIdx >= replayData.steps.length) {
    document.getElementById('pauseBtn').disabled = true;
    document.getElementById('stepBtn').disabled = true;
    finalizeReplayIfNeeded();
  }
}

/* ── Voice input: browser Web Speech first, optional macOS STT fallback ── */
let voiceActive = false;

function _voiceStatus(kind, msg) {
  const el = document.getElementById('voiceStatus');
  if (!el) return;
  if (!msg) { el.className = 'voice-status'; el.textContent = ''; return; }
  el.className = 'voice-status show ' + kind;
  el.textContent = msg;
}

function _resetVoiceBtn(btn, lbl) {
  btn.classList.remove('recording');
  btn.disabled = false;
  lbl.textContent = 'Voice input (en-IN)';
}

function toggleVoice() {
  const btn = document.getElementById('voiceBtn');
  const lbl = document.getElementById('voiceLbl');
  if (voiceMediaRecorder && voiceMediaRecorder.state === 'recording') { voiceMediaRecorder.stop(); return; }
  if (voiceRec) { voiceActive = false; try { voiceRec.stop(); } catch (e) {} return; }
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (SR) { _startWebSpeech(SR, btn, lbl); } else { _startServerSTT(btn, lbl); }
}

function _startWebSpeech(SR, btn, lbl, opts) {
  opts = opts || {};
  const rec = new SR();
  voiceRec = rec;
  rec.lang = opts.lang || 'en-IN';
  rec.continuous = false;
  rec.interimResults = true;
  rec.maxAlternatives = 1;
  try { if (opts.processLocally) rec.processLocally = true; } catch (e) {}
  let finalText = '';
  let stopped = false;
  btn.classList.add('recording');
  btn.disabled = false;
  lbl.textContent = 'Stop listening';
  _voiceStatus('listening', opts.processLocally ? 'Starting on-device speech…' : 'Starting the microphone…');

  rec.onstart = () => { if (voiceRec === rec) _voiceStatus('listening', 'Microphone is live — speak your request, then pause.'); };
  rec.onaudiostart = () => { if (voiceRec === rec) _voiceStatus('listening', 'Hearing audio… speak your request.'); };
  rec.onspeechstart = () => { if (voiceRec === rec) _voiceStatus('heard', 'Hearing speech…'); };
  rec.onresult = e => {
    if (voiceRec !== rec) return;
    let interim = '';
    for (let i = e.resultIndex; i < e.results.length; i++) {
      const alt = e.results[i][0];
      if (e.results[i].isFinal) finalText += alt.transcript + ' ';
      else interim += alt.transcript;
    }
    const live = (finalText + interim).trim();
    if (live) {
      document.getElementById('queryInput').value = live;
      _voiceStatus('heard', 'Heard: “' + live + '”');
    }
  };
  rec.onerror = e => {
    if (voiceRec !== rec) return;
    const kind = e.error || 'unknown';
    console.warn('Web Speech error:', kind);
    if (kind === 'aborted') return;
    if (kind === 'no-speech') {
      _voiceStatus('heard', 'I could not hear anything. Click Voice and try again, or type the request.');
      return;
    }
    if (kind === 'not-allowed' || kind === 'service-not-allowed' || kind === 'audio-capture') {
      stopped = true; voiceRec = null;
      _resetVoiceBtn(btn, lbl);
      _voiceStatus('error', _voicePermissionHelp(kind));
      return;
    }
    if (kind === 'language-not-supported') {
      stopped = true; voiceRec = null;
      _resetVoiceBtn(btn, lbl);
      _voiceStatus('error', 'Chrome does not support en-IN speech here. Type the request below, or try Safari.');
      return;
    }
    if (kind === 'network' && !opts.localAttempt) {
      stopped = true; voiceRec = null;
      _resetVoiceBtn(btn, lbl);
      _voiceStatus('listening', 'Browser cloud speech is unreachable — switching to on-device speech…');
      _tryLocalWebSpeech(SR, btn, lbl).then(ok => {
        if (!ok) _voiceStatus('error', 'Speech needs a network connection or an on-device language pack. Type the request below, or try again.');
      });
      return;
    }
    stopped = true; voiceRec = null;
    _resetVoiceBtn(btn, lbl);
    _voiceStatus('error', 'The browser speech service could not be reached (' + kind + '). Type the request below, or try again.');
  };
  rec.onend = () => {
    if (voiceRec !== rec) return;
    const wasStopped = stopped;
    voiceRec = null;
    _resetVoiceBtn(btn, lbl);
    const q = finalText.trim();
    if (q) {
      document.getElementById('queryInput').value = q;
      _voiceStatus('ok', 'Heard “' + q + '” — streaming the agent.');
      startReplay();
    } else if (!wasStopped) {
      _voiceStatus('heard', 'No words were captured. Click Voice and speak a little closer to the mic, or type the request.');
    }
  };
  try { rec.start(); }
  catch (err) {
    if (voiceRec === rec) voiceRec = null;
    _resetVoiceBtn(btn, lbl);
    if (err && (err.name === 'NotAllowedError' || err.name === 'SecurityError')) {
      _voiceStatus('error', _voicePermissionHelp('not-allowed'));
    } else {
      _voiceStatus('error', 'Could not start the microphone (' + (err && err.message ? err.message : err) + '). Type the request below.');
    }
  }
}

async function _tryLocalWebSpeech(SR, btn, lbl) {
  if (typeof SR.available !== 'function') return false;
  const langs = ['en-IN', 'en-US'];
  for (const lang of langs) {
    try {
      let status = await SR.available({ langs: [lang], processLocally: true });
      if (status === 'downloadable' && typeof SR.install === 'function') {
        _voiceStatus('listening', 'Downloading the on-device speech pack for ' + lang + '…');
        await SR.install({ langs: [lang], processLocally: true });
        status = await SR.available({ langs: [lang], processLocally: true });
      }
      if (status === 'available') {
        _startWebSpeech(SR, btn, lbl, { processLocally: true, localAttempt: true, lang: lang });
        return true;
      }
    } catch (e) {
      console.warn('Local speech unavailable:', lang, e && e.message ? e.message : e);
    }
  }
  return false;
}

function _voicePermissionHelp(kind) {
  if (kind === 'audio-capture') {
    return 'No microphone was found. Connect a microphone and try again, or type the request.';
  }
  return 'Microphone is blocked for this page.\n\nChrome: click the lock icon in the address bar → Site settings → Microphone → Allow, then reload.\nSafari: Website Settings → Microphone → Allow.\n\nOn macOS also check System Settings → Privacy & Security → Microphone and enable the browser. Then click Voice input again.';
}

function _startServerSTT(btn, lbl) {
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || typeof MediaRecorder === 'undefined') {
    _voiceStatus('error', 'Voice input needs Chrome or Safari, or microphone access. You can type the request instead.');
    _resetVoiceBtn(btn, lbl); return;
  }
  navigator.mediaDevices.getUserMedia({ audio: true }).then(stream => {
    voiceChunks = [];
    const mimeType = ['audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus','audio/ogg'].find(m => MediaRecorder.isTypeSupported(m)) || '';
    voiceMediaRecorder = new MediaRecorder(stream, mimeType ? { mimeType } : {});
    voiceMediaRecorder.ondataavailable = e => { if (e.data && e.data.size > 0) voiceChunks.push(e.data); };
    voiceMediaRecorder.onstop = async () => {
      stream.getTracks().forEach(t => t.stop());
      btn.classList.remove('recording'); lbl.textContent = 'Transcribing…'; btn.disabled = true;
      _voiceStatus('listening', 'Transcribing the recording…');
      const blob = new Blob(voiceChunks, { type: mimeType || 'audio/webm' });
      voiceChunks = [];
      try {
        const resp = await fetch('/api/stt', { method:'POST', headers:{'Content-Type':mimeType || 'audio/webm'}, body:blob });
        const result = await resp.json();
        if (result.text && result.text.trim()) {
          document.getElementById('queryInput').value = result.text.trim();
          _voiceStatus('ok', 'Heard “' + result.text.trim() + '” — streaming the agent.');
          startReplay();
        } else {
          _voiceStatus('error', _voiceError(result.error));
        }
      } catch(err) {
        console.error('STT server error:', err);
        _voiceStatus('error', _voiceError('Local speech transcription is unavailable.'));
      }
      btn.disabled = false; lbl.textContent = 'Voice input (en-IN)'; voiceMediaRecorder = null;
    };
    voiceMediaRecorder.onerror = e => {
      console.error('MediaRecorder error', e);
      stream.getTracks().forEach(t => t.stop());
      _voiceStatus('error', 'The recorder stopped unexpectedly. Type the request instead.');
      _resetVoiceBtn(btn, lbl); voiceMediaRecorder = null;
    };
    voiceMediaRecorder.start();
    btn.classList.add('recording'); lbl.textContent = 'Recording… click to stop';
    _voiceStatus('listening', 'Recording… speak, then click the button again to stop.');
  }).catch(err => {
    console.warn('Microphone access denied:', err);
    _voiceStatus('error', 'Microphone access was denied. Allow the mic for this page and try again.');
    _resetVoiceBtn(btn, lbl);
  });
}

function _voiceError(err) {
  const msg = String(err || '');
  if (/not authorized|authorization/i.test(msg)) {
    return 'macOS speech recognition is not enabled for the app that launched python3 demo_server.py (for example Antigravity IDE or Terminal) — granting it to Chrome does not apply to this helper.\n\nFix: System Settings → Privacy & Security → Speech Recognition, enable the app running the server, then restart the server. Or run the server from Terminal.app and grant Terminal. Browser voice input also failed here, so check the microphone permission for this page.';
  }
  if (/unavailable/i.test(msg)) {
    return 'Speech recognizer is unavailable for en-IN here. Please type the request or try Chrome/Safari voice input.';
  }
  if (/failed/i.test(msg)) {
    return 'Local transcription failed. Please type the request or try Chrome/Safari voice input.';
  }
  return msg || 'No speech detected. Please try again or type the request.';
}

async function loadBenchmark(force=false) {
  const btn = document.getElementById('rebenchBtn');
  btn.disabled = true;
  benchData = await (await fetch(`/api/benchmark?max_searches=${maxSearches}&force=${force ? 1 : 0}`)).json();
  btn.disabled = false;
  const a = benchData.agent, b = benchData.baseline;
  document.getElementById('k-score').textContent = a.score.toFixed(1);
  document.getElementById('k-score-sub').textContent = `Baseline: ${b.score.toFixed(1)} (+${(a.score - b.score).toFixed(1)})`;
  document.getElementById('k-acc').textContent = `${(a.accuracy * 100).toFixed(1)}%`;
  document.getElementById('k-acc-sub').textContent = `Baseline: ${(b.accuracy * 100).toFixed(1)}%`;
  document.getElementById('k-wrong').textContent = a.wrong_commits;
  document.getElementById('k-early').textContent = `${(a.early_share * 100).toFixed(1)}%`;
  document.getElementById('k-early-sub').textContent = `${a.early_words.toFixed(2)}w saved (oracle ${(a.oracle_share * 100).toFixed(1)}%)`;
  document.getElementById('k-search').textContent = a.searches.toFixed(2);
  document.getElementById('k-search-sub').textContent = `Wasted: ${a.wasted.toFixed(2)} (base ${b.searches.toFixed(2)})`;
  document.getElementById('tagBars').innerHTML = benchData.by_tag.map(t => {
    const baseTag = benchData.baseline_by_tag[t.tag] || { score: 20 };
    const wAgent = Math.min(100, (t.score / 50) * 100);
    const wBase = Math.min(100, (baseTag.score / 50) * 100);
    return `<div class="bar-item"><div class="bar-meta"><span><span class="pill">${t.tag}</span> (${t.requests} reqs · acc ${(t.accuracy*100).toFixed(0)}% · early ${(t.early_share*100).toFixed(1)}%)</span><span style="font-family:var(--font-mono);color:var(--emerald)">${t.score.toFixed(1)} <span style="color:var(--clay)">(vs ${baseTag.score.toFixed(1)})</span></span></div><div class="bar-track"><div class="bar-agent" style="width:${wAgent.toFixed(1)}%"></div><div class="bar-base-tick" style="left:${wBase.toFixed(1)}%"></div></div></div>`;
  }).join('');
  renderReqTable();
}
function renderReqTable() {
  if (!benchData) return;
  const tag = document.getElementById('reqTag').value;
  const q = document.getElementById('reqSearch').value.trim().toLowerCase();
  const rows = benchData.rows.filter(r => {
    const tagOk = tag === 'all' || (tag === 'plain' ? r.tags.length === 0 : r.tags.includes(tag));
    const qOk = !q || r.id.toLowerCase().includes(q) || r.text.toLowerCase().includes(q);
    return tagOk && qOk;
  }).slice(0, 80);
  document.getElementById('reqTableBody').innerHTML = rows.map(r => `
    <tr class="row-click" data-text="${escapeHtml(r.text)}" onclick="pickDevRequest(this.dataset.text)">
      <td style="font-family:var(--font-mono);font-weight:600;">${r.id}</td>
      <td>${r.tags.length ? r.tags.map(t => `<span class="pill warn">${t}</span>`).join(' ') : '<span class="pill">plain</span>'}</td>
      <td style="font-family:var(--font-mono);">${r.early_words}w</td>
      <td style="font-family:var(--font-mono);">${r.searches}</td>
      <td style="font-family:var(--font-mono);font-weight:700;color:var(--emerald);">${(r.score * 100).toFixed(1)}</td>
      <td style="max-width:300px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escapeHtml(r.text)}</td>
    </tr>`).join('');
}
function pickDevRequest(text) {
  document.getElementById('queryInput').value = text;
  activateTab('live');
  window.scrollTo({ top: 0, behavior: 'smooth' });
  startReplay();
}
async function initCatalogueFilters() {
  const meta = await (await fetch('/api/catalogue-meta')).json();
  fillSelect('catCategory', meta.categories, 'All categories');
  fillSelect('catBrand', meta.brands, 'All brands');
  fillSelect('catColour', meta.colours, 'All colours');
  loadCatalogue();
}
function fillSelect(id, items, firstLabel) {
  const sel = document.getElementById(id);
  sel.innerHTML = `<option value="">${firstLabel}</option>` + items.map(v => `<option value="${escapeHtml(v)}">${escapeHtml(v)}</option>`).join('');
}
async function loadCatalogue() {
  const params = new URLSearchParams({
    category: document.getElementById('catCategory').value,
    brand: document.getElementById('catBrand').value,
    colour: document.getElementById('catColour').value,
    max_price: document.getElementById('catMaxPrice').value,
  });
  const data = await (await fetch('/api/catalogue?' + params.toString())).json();
  document.getElementById('catCountPill').textContent = `${data.total} SKUs`;
  document.getElementById('catTableBody').innerHTML = data.items.map(p => `
    <tr><td style="font-family:var(--font-mono);color:var(--clay);font-weight:600;">${escapeHtml(p.product_id)}</td>
    <td style="font-weight:600;">${escapeHtml(p.title)}</td><td>${escapeHtml(p.brand)}</td><td>${escapeHtml(p.category)}</td>
    <td><span class="swatch" style="background:${COLOUR_HEX[p.colour] || '#94A3B8'}"></span>${escapeHtml(p.colour)}</td>
    <td>${p.size ? escapeHtml(p.size) : '—'}</td>
    <td style="font-family:var(--font-mono);font-weight:700;">₹${Number(p.price).toLocaleString('en-IN')}</td></tr>`).join('');
}
function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
/* ── Tabs ─────────────────────────────────────────────────────────────── */
const tabButtons = Array.from(document.querySelectorAll('.tab-btn'));
function activateTab(name, focus = false) {
  tabButtons.forEach(btn => {
    const active = btn.dataset.tab === name;
    btn.classList.toggle('active', active);
    btn.setAttribute('aria-selected', String(active));
    btn.tabIndex = active ? 0 : -1;
    if (active && focus) btn.focus();
  });
  document.querySelectorAll('.tab-panel').forEach(panel => {
    panel.hidden = panel.id !== 'tab-' + name;
  });
}
tabButtons.forEach((btn, i) => {
  btn.addEventListener('click', () => activateTab(btn.dataset.tab));
  btn.addEventListener('keydown', event => {
    const keys = ['ArrowLeft', 'ArrowRight', 'Home', 'End'];
    if (!keys.includes(event.key)) return;
    event.preventDefault();
    let next = i;
    if (event.key === 'ArrowRight') next = (i + 1) % tabButtons.length;
    if (event.key === 'ArrowLeft') next = (i - 1 + tabButtons.length) % tabButtons.length;
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = tabButtons.length - 1;
    activateTab(tabButtons[next].dataset.tab, true);
  });
});
runLiveOnce();
loadBenchmark(false);
initCatalogueFilters();

</script>
</body>
</html>
"""
