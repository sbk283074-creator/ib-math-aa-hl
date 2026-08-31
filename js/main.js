/* Shared JS for the IB Math AA HL learning site */
(function () {
  // Mobile sidebar toggle
  function toggleSidebar() {
    document.getElementById('sidebar').classList.toggle('open');
    document.getElementById('overlay').classList.toggle('show');
  }
  window.toggleSidebar = toggleSidebar;
  window.closeSidebar = function () {
    var s = document.getElementById('sidebar');
    var o = document.getElementById('overlay');
    if (s) s.classList.remove('open');
    if (o) o.classList.remove('show');
  };

  // Highlight current page in sidebar
  var path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.sidebar nav a').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href && href.split('/').pop() === path) a.classList.add('active');
  });

  // Smooth-scroll for in-page anchors with sticky offset
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var id = a.getAttribute('href');
      if (id.length > 1) {
        var el = document.querySelector(id);
        if (el) { e.preventDefault(); el.scrollIntoView({ behavior: 'smooth' }); }
      }
    });
  });
})();
