// Attach the saved frame (localStorage 'vedalex_frame') to the Nano Banana prompt box with a synthetic drop.
// Then add the real bottle photo as the 2nd image with the upload_image tool.
(async () => {
  const blob = await (await fetch(localStorage.getItem('vedalex_frame'))).blob();
  const file = new File([blob], 'frame.png', { type: 'image/png' });
  const dt = new DataTransfer(); dt.items.add(file);
  const box = document.querySelector('[contenteditable="true"], textarea');
  for (const t of ['dragenter', 'dragover', 'drop'])
    box.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true }));
  return 'dropped';
})();
