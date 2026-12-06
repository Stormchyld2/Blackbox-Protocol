# WEB02 — Your Game. Your Way.

Status: deployed and visually approved, 2026-12-06.

Authoritative website source: Stormchyld2/blackboxprotocol-ttrpg, website-block-3, index.html, commit bfe27b2f93ced830c8bf41d6548915f0bc4f678e. Deployment refresh on main: 58ce7251e22db95be30a86fb2044494581132a48. Deployment #155 succeeded: https://github.com/Stormchyld2/blackboxprotocol-ttrpg/actions/runs/47678990778.

Placement: after The Three Connected Games, before the featured Player’s Handbook and Character Creator. Reference snapshot only; website repository remains authoritative for executable website code. No rules changes. Reuses css/home.css section-band, era-footer and era-tile-light-sweep conventions and shared site styles. No additional artwork or dependencies.

## Approved HTML

```html
<section class="container section ways-to-play" aria-labelledby="ways-heading"><div class="section-band"><h2 id="ways-heading">Your Game. Your Way.</h2></div><div class="ways-grid"><article class="panel ways-card"><svg viewBox="0 0 64 48" width="64" height="48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 8Q17 4 30 12V40Q17 32 4 36Z M30 12Q43 4 56 8V36Q43 32 30 40Z"/><path stroke="#ff4545" d="M30 12V40"/></svg><h3>Traditional Tabletop</h3><p>Rulebooks, printed character sheets, physical dice and pencils. Everything you need to play without technology.</p></article><article class="panel ways-card"><svg viewBox="0 0 64 48" width="64" height="48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3 10Q13 6 23 12V38Q13 32 3 35Z M23 12Q31 7 39 10V35Q31 32 23 38Z"/><rect x="43" y="10" width="18" height="32" rx="3"/><path stroke="#ff4545" d="M49 36H55"/></svg><h3>Hybrid Tabletop</h3><p>Combine traditional tabletop gaming with optional digital tools. Choose what works best for your group.</p></article><article class="panel ways-card"><svg viewBox="0 0 64 48" width="64" height="48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="5" width="42" height="29" rx="2"/><path d="M24 34V42M14 42H34"/><rect x="48" y="15" width="13" height="27" rx="2"/><path stroke="#ff4545" d="M12 15H35M53 37H56"/></svg><h3>Digital-Assisted Tabletop</h3><p>Use GM Command and Blackbox OS for an integrated, locally connected tabletop experience.</p></article></div><p class="era-footer ways-ownership"><span>One ruleset.</span><span>Three ways to play.</span><span>No required accounts.</span><span>No subscriptions.</span><span>Your game belongs to you.</span></p></section>
```

## Approved inline styles

```html
<style>.ways-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:clamp(12px,1.5vw,24px)}main .ways-card{background:linear-gradient(135deg,#24262a,#08090a);border:1px solid #a52b25;border-radius:16px;text-align:center;padding:clamp(16px,2vw,28px);display:flex;flex-direction:column;align-items:center;gap:.65rem}.ways-card svg{color:var(--ink);flex:none}.ways-card h3{font-size:clamp(1.1rem,1.5vw,1.5rem);font-style:italic;text-transform:uppercase;margin:0}.ways-card p{color:var(--muted);margin:0;font-size:.95rem}.ways-card{position:relative;isolation:isolate;overflow:hidden}.ways-card::before{content:"";position:absolute;inset:0;border-radius:inherit;z-index:1;pointer-events:none;background:linear-gradient(110deg,transparent 35%,rgba(255,180,160,.22) 50%,transparent 65%);background-size:300% 100%;background-position:150% 0;background-repeat:no-repeat;opacity:0}@media(hover:hover) and (pointer:fine){.ways-card:hover::before{animation:era-tile-light-sweep .65s ease-out}}@media(prefers-reduced-motion:reduce){.ways-card:hover::before{animation:none}}main .ways-ownership{margin:1rem 0 0}</style>
```

## Deployment procedure

Commit website source to website-block-3, then refresh .github/workflows/deploy-preview.yml on main to trigger the established FTPS workflow. Verify Actions and live revision; do not change credentials.
