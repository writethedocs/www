// Pass the code from a tagged link along to Tito.
//
// Links in our emails and posts carry a code that names the email or post,
// like `?ref=email-2027-01-early-bird`. This remembers the newest code for a
// day, across tabs, and adds it to links to our ticket store, so Tito can show
// which email or post an order came from. The code says nothing about the
// reader, and is only sent to Tito, when they follow a ticket link.

(() => {
  const storageKey = 'ticket-source';
  const maxAge = 24 * 60 * 60 * 1000;  // a day, in milliseconds

  const params = new URLSearchParams(window.location.search);
  let code = params.get('ref') || params.get('utm_campaign');
  if (!/^[\w-]{1,80}$/.test(code || '')) code = null;

  // Some privacy settings block storage. The code then only works on the page
  // that the tagged link opens.
  try {
    if (code) {
      localStorage.setItem(storageKey, JSON.stringify({ code, saved: Date.now() }));
    } else {
      const stored = JSON.parse(localStorage.getItem(storageKey));
      if (stored && Date.now() - stored.saved < maxAge) {
        code = stored.code;
      } else {
        localStorage.removeItem(storageKey);
      }
    }
  } catch (error) { /* carry on without storage */ }

  if (!code) return;

  document.querySelectorAll('a[href*="ti.to/"]').forEach((link) => {
    if (link.hostname !== 'ti.to') return;
    const url = new URL(link.href);
    // A link that already has its own code keeps it.
    if (url.searchParams.has('source')) return;
    // Tito's source reports use `source`. It also saves `utm_` tags on the
    // order, which covers a code that isn't set up in Source Tracking.
    url.searchParams.set('source', code);
    if (!url.searchParams.has('utm_campaign')) url.searchParams.set('utm_campaign', code);
    link.href = url.href;
  });
})();
