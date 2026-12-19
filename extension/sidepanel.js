const VAULT_DB = 'scraper_ext_vault';
const VAULT_STORE = 'keys';
const VAULT_KEY_ID = 'aes_gcm_key';

let currentRecords = [];

function openVaultDb() {
  return new Promise((resolve, reject) => {
    const req = indexedDB.open(VAULT_DB, 1);
    req.onupgradeneeded = () => {
      if (!req.result.objectStoreNames.contains(VAULT_STORE)) {
        req.result.createObjectStore(VAULT_STORE);
      }
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}

async function getOrCreateAesKey() {
  const db = await openVaultDb();
  const existing = await new Promise((resolve, reject) => {
    const tx = db.transaction(VAULT_STORE, 'readonly');
    const getReq = tx.objectStore(VAULT_STORE).get(VAULT_KEY_ID);
    getReq.onsuccess = () => resolve(getReq.result || null);
    getReq.onerror = () => reject(getReq.error);
  });
  if (existing) {
    db.close();
    return existing;
  }
  const key = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
  await new Promise((resolve, reject) => {
    const tx = db.transaction(VAULT_STORE, 'readwrite');
    const putReq = tx.objectStore(VAULT_STORE).put(key, VAULT_KEY_ID);
    putReq.onsuccess = () => resolve();
    putReq.onerror = () => reject(putReq.error);
  });
  db.close();
  return key;
}

async function encryptPayload(obj) {
  const key = await getOrCreateAesKey();
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const data = new TextEncoder().encode(JSON.stringify(obj));
  const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, data);
  return { iv: Array.from(iv), ct: Array.from(new Uint8Array(cipher)) };
}

function renderRows(records) {
  const tbody = document.getElementById('rows-body');
  tbody.replaceChildren();
  for (const r of records) {
    const tr = document.createElement('tr');
    for (const val of [r.refId, r.entity, r.category, r.dateStr]) {
      const td = document.createElement('td');
      td.textContent = String(val || '');
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }
}

document.getElementById('btn-save').addEventListener('click', async () => {
  const endpoint = document.getElementById('endpoint').value.trim();
  const token = document.getElementById('token').value.trim();
  const encryptedVault = await encryptPayload({ endpoint, token });
  await chrome.storage.local.set({ encryptedVault });
  document.getElementById('status').textContent = 'Encrypted settings saved in AES-GCM vault.';
});

document.getElementById('btn-scan').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab?.id) return;
  await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['content.js'] });
  const resp = await chrome.tabs.sendMessage(tab.id, { type: 'EXTRACT_ACTIVE_DOM' });
  currentRecords = resp?.records || [];
  renderRows(currentRecords);
  document.getElementById('status').textContent = `Extracted ${currentRecords.length} deduplicated rows.`;
});

document.getElementById('btn-csv').addEventListener('click', () => {
  const header = ['refId', 'entity', 'category', 'dateStr', 'dedupKey'];
  const csvRows = [header.join(',')].concat(
    currentRecords.map((r) => header.map((k) => `"${String(r[k] || '').replace(/"/g, '""')}"`).join(','))
  );
  const blob = new Blob(['\uFEFF' + csvRows.join('\n')], { type: 'text/csv;charset=utf-8;' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'sidepanel_export.csv';
  a.click();
});
