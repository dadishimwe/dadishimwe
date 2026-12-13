(function () {
  'use strict';

  var API = 'https://github-contributions-api.jogruber.de/v4';
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  function parseDateYmd(ymd) {
    var p = ymd.split('-').map(Number);
    return new Date(p[0], p[1] - 1, p[2]);
  }

  function formatLongDate(d) {
    return d.toLocaleDateString(undefined, {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  }

  function contributionLabel(count) {
    if (count === 1) return '1 contribution';
    return count + ' contributions';
  }

  function buildWeeks(contributions) {
    if (!contributions.length) return [];
    var first = parseDateYmd(contributions[0].date);
    var pad = first.getDay();
    var cells = [];
    var i;
    for (i = 0; i < pad; i++) cells.push(null);
    contributions.forEach(function (c) {
      cells.push(c);
    });
    while (cells.length % 7 !== 0) cells.push(null);
    var weeks = [];
    for (i = 0; i < cells.length; i += 7) {
      weeks.push(cells.slice(i, i + 7));
    }
    return weeks;
  }

  function monthLabelsForWeeks(weeks) {
    var labels = [];
    var lastMonth = -1;
    weeks.forEach(function (week, wi) {
      var label = '';
      for (var di = 0; di < week.length; di++) {
        var cell = week[di];
        if (cell && cell.date) {
          var d = parseDateYmd(cell.date);
          var m = d.getMonth();
          if (m !== lastMonth) {
            label = MONTHS[m];
            lastMonth = m;
          }
          break;
        }
      }
      labels.push({ week: wi, text: label });
    });
    return labels;
  }

  function initWidget(root) {
    var username = root.getAttribute('data-username');
    if (!username) return;

    var yearsBack = parseInt(root.getAttribute('data-years-back') || '5', 10);
    var currentYear = new Date().getFullYear();
    var years = [];
    for (var y = currentYear; y >= currentYear - yearsBack + 1; y--) {
      years.push(y);
    }

    var yearsEl = root.querySelector('.github-contrib__years');
    var statusEl = root.querySelector('.github-contrib__status');
    var monthsEl = root.querySelector('.github-contrib__months');
    var gridEl = root.querySelector('.github-contrib__grid');
    var totalEl = root.querySelector('.github-contrib__total');
    var tooltipEl = root.querySelector('.github-contrib__tooltip');

    var selectedYear = currentYear;
    var cache = {};
    var hideTooltipTimer;

    function setStatus(msg) {
      if (statusEl) statusEl.textContent = msg || '';
    }

    function showTooltip(text, target) {
      if (!tooltipEl || !text) return;
      tooltipEl.textContent = text;
      tooltipEl.hidden = false;
      var rect = target.getBoundingClientRect();
      var tt = tooltipEl.getBoundingClientRect();
      var left = rect.left + rect.width / 2 - tt.width / 2;
      var top = rect.top - tt.height - 8;
      if (left < 8) left = 8;
      if (left + tt.width > window.innerWidth - 8) {
        left = window.innerWidth - tt.width - 8;
      }
      if (top < 8) top = rect.bottom + 8;
      tooltipEl.style.left = left + 'px';
      tooltipEl.style.top = top + 'px';
    }

    function hideTooltip() {
      if (tooltipEl) tooltipEl.hidden = true;
    }

    function bindCellEvents(btn, count, dateStr) {
      var d = parseDateYmd(dateStr);
      var tip = contributionLabel(count) + ' on ' + formatLongDate(d);
      btn.setAttribute('aria-label', tip);
      btn.addEventListener('mouseenter', function () {
        clearTimeout(hideTooltipTimer);
        showTooltip(tip, btn);
      });
      btn.addEventListener('mouseleave', function () {
        hideTooltipTimer = setTimeout(hideTooltip, 100);
      });
      btn.addEventListener('focus', function () {
        showTooltip(tip, btn);
      });
      btn.addEventListener('blur', hideTooltip);
    }

    function renderCalendar(data, year) {
      var contributions = data.contributions || [];
      var weeks = buildWeeks(contributions);
      var total =
        (data.total && data.total[String(year)]) ||
        contributions.reduce(function (sum, c) {
          return sum + (c.count || 0);
        }, 0);

      gridEl.classList.remove('github-contrib__grid--loading');
      gridEl.innerHTML = '';
      gridEl.setAttribute(
        'aria-label',
        total + ' contributions in ' + year
      );

      weeks.forEach(function (week) {
        var col = document.createElement('div');
        col.className = 'github-contrib__week';
        week.forEach(function (cell) {
          var btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'github-contrib__cell';
          if (!cell) {
            btn.classList.add('github-contrib__cell--empty');
            btn.disabled = true;
            btn.tabIndex = -1;
          } else {
            var level = Math.min(4, Math.max(0, cell.level || 0));
            if (cell.count === 0) level = 0;
            btn.classList.add('github-contrib__cell--l' + level);
            bindCellEvents(btn, cell.count || 0, cell.date);
          }
          col.appendChild(btn);
        });
        gridEl.appendChild(col);
      });

      monthsEl.innerHTML = '';
      var labels = monthLabelsForWeeks(weeks);
      labels.forEach(function (item) {
        if (!item.text) return;
        var span = document.createElement('span');
        span.textContent = item.text;
        span.style.gridColumn = String(item.week + 1);
        monthsEl.appendChild(span);
      });
      monthsEl.style.setProperty('--gh-week-count', String(weeks.length));

      if (totalEl) {
        totalEl.textContent =
          total.toLocaleString() + ' contributions in ' + year;
      }
    }

    function renderError() {
      gridEl.classList.remove('github-contrib__grid--loading');
      gridEl.innerHTML = '';
      setStatus('Could not load contributions.');
      if (totalEl) {
        totalEl.textContent = 'Try again later or open the profile link below.';
      }
    }

    function loadYear(year) {
      selectedYear = year;
      yearsEl.querySelectorAll('button').forEach(function (btn) {
        btn.setAttribute('aria-pressed', btn.getAttribute('data-year') === String(year) ? 'true' : 'false');
      });

      if (cache[year]) {
        setStatus('');
        renderCalendar(cache[year], year);
        return;
      }

      gridEl.classList.add('github-contrib__grid--loading');
      gridEl.innerHTML = '';
      setStatus('Loading…');
      if (totalEl) totalEl.textContent = '';

      fetch(API + '/' + encodeURIComponent(username) + '?y=' + year)
        .then(function (res) {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          return res.json();
        })
        .then(function (data) {
          cache[year] = data;
          setStatus('');
          renderCalendar(data, year);
        })
        .catch(function () {
          renderError();
        });
    }

    years.forEach(function (year) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'github-contrib__year';
      btn.textContent = String(year);
      btn.setAttribute('data-year', String(year));
      btn.setAttribute('aria-pressed', year === selectedYear ? 'true' : 'false');
      btn.addEventListener('click', function () {
        loadYear(year);
      });
      yearsEl.appendChild(btn);
    });

    loadYear(selectedYear);
  }

  function boot() {
    document.querySelectorAll('.github-contrib__widget').forEach(initWidget);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();