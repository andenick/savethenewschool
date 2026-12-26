(function () {
  var bar = document.getElementById('chron-filter');
  if (!bar) { return; }
  bar.hidden = false;
  var buttons = bar.querySelectorAll('button');
  var entries = document.querySelectorAll('.entry');
  var count = document.getElementById('chron-count');
  var total = entries.length;
  function apply(topic) {
    var shown = 0;
    Array.prototype.forEach.call(entries, function (e) {
      var hide = topic !== 'all' && e.getAttribute('data-topic') !== topic;
      e.hidden = hide;
      if (!hide) { shown += 1; }
    });
    Array.prototype.forEach.call(document.querySelectorAll('.month'), function (m) {
      m.hidden = !m.querySelector('.entry:not([hidden])');
    });
    Array.prototype.forEach.call(document.querySelectorAll('.year-group'), function (y) {
      y.hidden = !y.querySelector('.entry:not([hidden])');
    });
    // Jump links must point to years still shown by the topic filter.
    Array.prototype.forEach.call(document.querySelectorAll('.year-nav a[href^="#y"]'), function (link) {
      var group = document.getElementById(link.hash.slice(1));
      link.hidden = !group || group.hidden;
    });
    Array.prototype.forEach.call(buttons, function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-topic') === topic ? 'true' : 'false');
    });
    count.textContent = topic === 'all' ? total + ' entries' : shown + ' of ' + total + ' entries';
  }
  Array.prototype.forEach.call(buttons, function (b) {
    b.addEventListener('click', function () { apply(b.getAttribute('data-topic')); });
  });
}());
