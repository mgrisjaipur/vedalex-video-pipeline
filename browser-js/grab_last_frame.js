// Grab the LAST frame of a generated clip as a PNG File and keep it as a data URL in localStorage,
// so it can be used as Nano Banana input and as the Kling start frame (keeps the same people and place).
(async () => {
  const URL_ = 'https://d8j0ntlcm91z4.cloudfront.net/....mp4';
  const v = document.createElement('video');
  v.crossOrigin = 'anonymous'; v.muted = true;
  v.src = URL.createObjectURL(await (await fetch(URL_)).blob());
  await new Promise(r => v.onloadedmetadata = r);
  v.currentTime = Math.max(0, v.duration - 0.05);
  await new Promise(r => v.onseeked = r);
  const c = document.createElement('canvas');
  c.width = v.videoWidth; c.height = v.videoHeight;
  c.getContext('2d').drawImage(v, 0, 0);
  localStorage.setItem('vedalex_frame', c.toDataURL('image/png'));
  return `${c.width}x${c.height} saved`;
})();
