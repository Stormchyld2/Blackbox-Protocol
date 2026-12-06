# WEB03.2 cover interactions

Remove bottom Player’s Handbook and Explore the World buttons. Covers open existing book lightboxes. World Archive remains in primary navigation. Reuse homepage perimeter flare and quick hover flash; respect reduced motion.

```css
.quickstart-book .book-trigger{position:relative;isolation:isolate;width:min(100%,17rem);margin:auto;border-radius:3px}.quickstart-book .book-trigger::after{content:"";position:absolute;inset:0;padding:2px;border-radius:inherit;pointer-events:none;background:conic-gradient(from var(--showcase-flare-angle),transparent 0deg,transparent 305deg,#a20b08 323deg,#ff3828 342deg,#fff2e5 352deg,#ff3828 356deg,transparent 360deg);mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);mask-composite:exclude;animation:showcase-perimeter-flare 8s linear infinite}.quickstart-book:nth-child(2) .book-trigger::after{animation-delay:-4s}@media(prefers-reduced-motion:reduce){.quickstart-book .book-trigger::after{animation:none}}
```
