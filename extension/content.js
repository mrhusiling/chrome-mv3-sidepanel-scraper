// Read-only DOM extraction helper injected into the active public tab
(() => {
  function extractStructuredRows() {
    const rows = [];
    const seenKeys = new Set();
    const tableRows = document.querySelectorAll('table tbody tr, article.listing-card');

    for (const el of tableRows) {
      const cells = Array.from(el.querySelectorAll('td, .cell, [data-field]')).map((n) => n.textContent.trim());
      const refId = cells[0] || el.getAttribute('data-ref') || `REC-${rows.length + 1}`;
      const entity = cells[1] || el.querySelector('.title, h3')?.textContent?.trim() || 'Ac** Ve****';
      const category = cells[2] || 'General';
      const dateStr = cells[3] || '';
      const dedupKey = `${refId}|${entity}|${category}|${dateStr}`;
      if (seenKeys.has(dedupKey)) continue;
      seenKeys.add(dedupKey);
      rows.push({ refId, entity, category, dateStr, dedupKey });
    }
    return rows;
  }

  chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
    if (msg?.type === 'EXTRACT_ACTIVE_DOM') {
      sendResponse({ ok: true, records: extractStructuredRows() });
    }
  });
})();
