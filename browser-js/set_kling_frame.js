// Put an image into Kling's Start frame (first call) or End frame (second call: after the start frame
// is filled the same single input[type=file] takes the end frame).
// KEY: localStorage key holding a data URL ('vedalex_frame' for the start, 'vedalex_end' for the end image).
// To save a Nano Banana result: in its tab fetch img[alt="raw media image"] -> dataURL -> localStorage.
(async () => {
  const KEY = 'vedalex_frame';
  const blob = await (await fetch(localStorage.getItem(KEY))).blob();
  const dt = new DataTransfer(); dt.items.add(new File([blob], KEY + '.png', { type: 'image/png' }));
  const input = document.querySelector('input[type=file]');
  input.files = dt.files;
  input.dispatchEvent(new Event('change', { bubbles: true }));
  return 'set ' + KEY;
})();
