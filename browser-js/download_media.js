// Download one generated clip/audio to the Downloads folder (C:\Users\hp\Downloads) via a blob link.
// Name files vedalex_<product>_s1.mp4 ... _s4.mp4 and vedalex_<product>_vo.mp3 so configs can find them.
(async () => {
  const URL_ = 'https://d8j0ntlcm91z4.cloudfront.net/....mp4';
  const NAME = 'vedalex_product_s1.mp4';
  const blob = await (await fetch(URL_)).blob();
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = NAME;
  document.body.appendChild(a); a.click(); a.remove();
  return `${NAME} ${(blob.size / 1e6).toFixed(1)} MB`;
})();
