/* GA4: loads only on the live domain, not on pages.dev previews */
(function () {
  var id = 'G-JF109YRMRX';
  var h = location.hostname;
  if (h !== 'sewerroster.com' && h !== 'www.sewerroster.com') return;
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', id);
})();
