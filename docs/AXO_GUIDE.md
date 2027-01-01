# AI agent guide

Everything an assistant needs is in the HTML, without running scripts.

- Stable anchors: `/#services`, `/#work`, `/#experience`, `/#reviews`, `/#guides`, `/#faq`, `/#contact`. Do not rename them.
- Contact form `#form`: fields `name`, `email`, `phone` (optional), `service` (tick boxes), `message`. It posts to Web3Forms with or without JavaScript.
- Errors appear in `#e-name`, `#e-email` and `#e-msg`; the overall result in `#f-out` (`role="status"`). Success leads to `/thank-you`.
- `botcheck` is a hidden spam trap. People and agents leave it empty.
- Use links to go somewhere and buttons to do something.
