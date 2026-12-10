// Higgsfield prompt box freezes when long text is typed key by key.
// Clear it first (ctrl+a, BackSpace), then run this in the page (javascript_tool) to paste the prompt in one go.
// Replace PROMPT. Works for /ai/video (Kling) and /ai/image (Nano Banana Pro).
(() => {
  const PROMPT = `PASTE PROMPT HERE`;
  const box = document.querySelector('[contenteditable="true"], textarea');
  box.focus();
  const dt = new DataTransfer();
  dt.setData('text/plain', PROMPT);
  box.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
  return (box.innerText || box.value).slice(0, 80);
})();
