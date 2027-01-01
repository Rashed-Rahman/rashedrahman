# Performance report, 1 January 2027

Speed was already excellent and this work kept it. These are laboratory results: Lighthouse, emulated phone, a local copy of the site with Google Tag Manager blocked. Live scores can be lower because Tag Manager adds scripts.

| Page | Before: perf/access/best/SEO | After | LCP | CLS | Blocking time |
|---|---|---|---|---|---|
| / | 100/100/100/100 | 100/100/100/100 | 0.9 s to 0.9 s | 0 to 0.002 | 0 ms to 0 ms |
| /about | 100/100/100/100 | 100/100/100/100 | 1.4 s to 1.4 s | 0 to 0.011 | 0 ms to 0 ms |
| /gohighlevel-expert | 100/100/100/100 | 100/100/100/100 | 0.8 s to 0.8 s | 0.012 to 0.012 | 0 ms to 0 ms |
| /blog | 100/100/100/100 | 100/100/100/100 | 0.8 s to 0.8 s | 0.008 to 0.008 | 0 ms to 0 ms |
| /blog/gohighlevel-pricing | 100/100/100/100 | 100/100/100/100 | 1.4 s to 1.4 s | 0 to 0 | 0 ms to 0 ms |

- Real-user data: Search Console has too few visitors to report Core Web Vitals. INP is therefore Not Tested; blocking time is the lab stand-in.
- PageSpeed Insights: Not Tested, its daily quota was used up.
- Main share image: 353 KB to about 73 KB.
