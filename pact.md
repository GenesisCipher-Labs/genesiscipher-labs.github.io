---
title: Pact · Invoices for creators
permalink: /pact/
description: Turn a brand email into an invoice on your device. Review the fee, preview the PDF and keep track of what clients owe you.
apple_app_id: 6790888314
preview_image: /media/pact-invoice-share.jpg
preview_image_alt: A sample creator invoice ready to preview in Pact.
walkthrough: true
---

<style>
body:has(.pact-intro) { max-width:960px; color:#241a38; padding:0 clamp(16px,4vw,36px); }
body:has(.pact-intro) nav { align-items:center; gap:clamp(12px,2vw,22px); padding-bottom:1rem; border-bottom:1px solid #e5dfef; }
body:has(.pact-intro) nav a { color:#503779; text-decoration:none; padding:6px 0; }
body:has(.pact-intro) nav a:first-child { margin-inline-end:auto; font-weight:700; color:#241a38; }
body:has(.pact-intro) nav a:hover { text-decoration:underline; }
@media(max-width:440px) { body:has(.pact-intro) nav { font-size:.875rem; gap:10px; } }
.pact-intro { display:grid; grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr); align-items:center; gap:clamp(24px,5vw,48px); margin:2rem 0; }
.pact-intro h1 { font-size:clamp(2.45rem,6vw,4.25rem); line-height:1.04; letter-spacing:-.045em; margin:.25em 0; }
.pact-intro p { line-height:1.55; }
.pact-brand { color:#5136a5; font-weight:700; }
.pact-install { display:inline-block; padding:.8em 1.15em; margin:.4em 0; color:white; background:#452aa1; border-radius:12px; font-weight:650; text-decoration:none; }
.pact-stores { display:flex; flex-wrap:wrap; gap:8px; }
.pact-stores a:not(:first-child) { background:transparent; color:#452aa1; box-shadow:inset 0 0 0 1px #70589c; }
.pact-demos { --demo-text:#241a38; --demo-border:#b5a9c8; --demo-active:#452aa1; --demo-active-ink:white; --demo-focus:#5832bc; padding:clamp(14px,2vw,22px); border-radius:20px; background:#f5f1f9; }
.pact-intro summary { cursor:pointer; padding:.8em 0; }
@media(max-width:620px) { .pact-intro { grid-template-columns:1fr; } }
</style>

<section class="pact-intro" aria-labelledby="pact-title">
  <div>
    <span class="pact-brand">Pact for creators</span>
    <h1 id="pact-title">Turn a brand email into an invoice.</h1>
    <p>Paste the brief. Check the fee and terms Pact found on your device, then preview the PDF before you send it. Your Payments screen keeps the due date in sight.</p>
    <div class="pact-stores" data-stores>
      <a class="pact-install" data-store="iphone" href="https://apps.apple.com/app/id6790888314" aria-label="Get Pact on the App Store">App Store</a>
      <a class="pact-install" data-store="android" href="https://play.google.com/store/apps/details?id=com.genesiscipher.pact" aria-label="Get Pact on Google Play">Google Play</a>
    </div>
    <p>Your first three invoices are free on Apple devices. Pact is free on Android.</p>
    <details><summary>What does Pact Pro add on Apple devices?</summary><p>Send unlimited invoices with your own logo on the PDF. As you work with repeat clients, Pact can forecast when a brand is likely to pay from its payment history.</p></details>
  </div>
  <div class="pact-demos" data-walkthroughs>
    <fieldset class="demo-selector">
      <legend>Watch Pact on your phone</legend>
      <div class="demo-options">
        <label><input id="demo-iphone" name="demo-platform" type="radio" value="iphone" checked><span>iPhone</span></label>
        <label><input id="demo-android" name="demo-platform" type="radio" value="android"><span>Android</span></label>
      </div>
    </fieldset>
    <div data-film="iphone">
      <h2>Preview your invoice.</h2>
      <video controls playsinline preload="none" loading="lazy" width="664" height="1440" poster="/media/pact-invoice-poster.jpg" aria-label="From a brand brief to a finished invoice in Pact on iPhone">
        <source src="/media/pact-invoice.mp4" type="video/mp4">
        <a href="/media/pact-invoice.mp4">Open the invoice walkthrough</a>
      </video>
      <details><summary>Read the walkthrough</summary><p>Open a new deal and paste the brand’s message. Tap Extract and review the client, fee and due date. Confirm to create the invoice. Open Preview PDF to check the document before sharing it.</p></details>
    </div>
    <div data-film="android">
      <h2>Review the brand’s terms.</h2>
      <video controls playsinline preload="none" loading="lazy" width="720" height="1600" poster="/media/pact-android-brief-poster.jpg" aria-label="Extract and review a sample brand email in Pact on Android">
        <source src="/media/pact-android-brief.mp4" type="video/mp4">
        <a href="/media/pact-android-brief.mp4">Open the brand email walkthrough</a>
      </video>
      <details><summary>Read the walkthrough</summary><p>Open New deal and choose Sample. Tap Extract to review the brand, fee, work and payment terms. Paste your own brand email when you’re ready to create an invoice.</p></details>
    </div>
    <div class="demo-share">
      <button type="button" data-share-demo hidden>Share walkthrough</button>
      <input type="text" data-demo-link aria-label="Walkthrough link" readonly hidden>
      <span role="status"></span>
    </div>
  </div>
</section>

Features differ between Apple and Android versions.

- [Support](/pact/support/)
- [Privacy policy](/pact/privacy/)
- [Android privacy policy](/pact/android/privacy/)
- [Terms](/pact/terms/)
