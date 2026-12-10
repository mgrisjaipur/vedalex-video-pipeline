// List generated media URLs on the current Higgsfield page (newest first).
// The container cannot fetch cloudfront directly (proxy 403), so download in the browser (download_media.js).
[...new Set([...document.querySelectorAll('video source, video, img')]
  .map(e => e.currentSrc || e.src)
  .filter(u => u && u.includes('cloudfront.net')))];
