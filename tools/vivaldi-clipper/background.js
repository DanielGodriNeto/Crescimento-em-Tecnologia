function slugify(text) {
  return (text || "pagina")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 60) || "pagina";
}

function timestamp() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
}

async function captureAndSave(tab) {
  if (!tab?.id || !tab.url || tab.url.startsWith("chrome://") || tab.url.startsWith("vivaldi://")) {
    return;
  }

  const [{ result }] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      const html = document.documentElement.outerHTML;
      const meta = `<!-- SOURCE_URL: ${location.href} | SAVED_AT: ${new Date().toISOString()} -->\n`;
      return {
        title: document.title,
        content: meta + "<!doctype html>\n" + html
      };
    }
  });

  const filename = `inbox-cursos/${timestamp()}_${slugify(result.title)}.html`;
  const dataUrl = "data:text/html;charset=utf-8," + encodeURIComponent(result.content);

  await chrome.downloads.download({
    url: dataUrl,
    filename,
    saveAs: false,
    conflictAction: "uniquify"
  });

  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: (savedName) => {
      const el = document.createElement("div");
      el.textContent = `Salvo: ${savedName}`;
      Object.assign(el.style, {
        position: "fixed",
        bottom: "18px",
        right: "18px",
        zIndex: "2147483647",
        background: "#1d1a16",
        color: "#f6f1e7",
        padding: "10px 14px",
        borderRadius: "6px",
        font: "600 13px/1.3 system-ui, sans-serif",
        boxShadow: "0 4px 16px rgba(0,0,0,0.28)"
      });
      document.body.appendChild(el);
      setTimeout(() => el.remove(), 1800);
    },
    args: [filename]
  });
}

chrome.commands.onCommand.addListener(async (command) => {
  if (command !== "save-page") return;
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  await captureAndSave(tab);
});

chrome.action.onClicked.addListener(async (tab) => {
  await captureAndSave(tab);
});
