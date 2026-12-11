/* Generado por fuente/build.py a partir de fuente/js/ — no editar aquí. */
/**
 * core.js — Shared helpers for the Clubhouse site (adapted from the Villa Marea template), exposed as window.Club.
 *   - Math helpers (clamp, lerp, progress, easing).
 *   - Text splitting for [data-split="chars"] and [data-split="words"] (runs immediately).
 *   - One requestAnimationFrame loop for every scroll-linked effect ("scenes"): each scene can
 *     implement measure(viewport) — called on load/resize, reads layout — and
 *     render(scrollY, viewport) — called once per frame while scrolling, only writes styles.
 * Must be loaded before the other scripts (all scripts use defer, so order is kept).
 */
(function (window, document) {
  'use strict';

  var reducedQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  var scenes = [];
  var viewport = { width: window.innerWidth, height: window.innerHeight };
  var frameRequested = false;
  var measureTimer = null;

  /**
   * Limits a number to a range.
   * @param {number} value - Number to limit.
   * @param {number} min - Lower bound.
   * @param {number} max - Upper bound.
   * @returns {number} The clamped value.
   */
  function clamp(value, min, max) {
    return Math.min(max, Math.max(min, value));
  }

  /**
   * Linear interpolation between two numbers.
   * @param {number} from - Value at t = 0.
   * @param {number} to - Value at t = 1.
   * @param {number} t - Position between 0 and 1.
   * @returns {number} The interpolated value.
   */
  function lerp(from, to, t) {
    return from + (to - from) * t;
  }

  /**
   * Converts a value into a 0–1 progress between two bounds.
   * @param {number} value - Current value.
   * @param {number} start - Value that maps to 0.
   * @param {number} end - Value that maps to 1.
   * @returns {number} Progress clamped to 0–1.
   */
  function progress(value, start, end) {
    if (end === start) return value >= end ? 1 : 0;
    return clamp((value - start) / (end - start), 0, 1);
  }

  /** Easing curves; each takes and returns a number between 0 and 1. */
  var ease = {
    outQuad: function (t) { return 1 - (1 - t) * (1 - t); },
    outCubic: function (t) { return 1 - Math.pow(1 - t, 3); },
    inOutCubic: function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  };

  /**
   * Distance from the top of the document to an element (ignores the current scroll position).
   * Only call it on elements that are neither sticky nor transformed, or the value will drift.
   * @param {Element} element - Element to measure.
   * @returns {number} Top offset in CSS pixels.
   */
  function pageTop(element) {
    return element.getBoundingClientRect().top + window.scrollY;
  }

  /**
   * Wraps every character of an element in <span class="char">, keeping a running index in --i
   * so consecutive lines of the same heading animate as one sequence.
   * @param {Element} element - Element whose text gets split.
   * @param {number} startIndex - Index of the first character.
   * @returns {number} Index to use for the next element of the same group.
   */
  function splitChars(element, startIndex) {
    var text = element.textContent.trim();
    var index = startIndex;
    element.textContent = '';
    Array.prototype.forEach.call(text, function (character) {
      var span = document.createElement('span');
      span.className = 'char';
      span.textContent = character;
      span.style.setProperty('--i', index);
      element.appendChild(span);
      index += 1;
    });
    return index;
  }

  /**
   * Wraps every word in .word > .word__mask > .word__in (the mask hides the word until it slides up).
   * Spaces stay as text nodes so screen readers and copy/paste read a normal sentence.
   * @param {Element} element - Element whose text gets split.
   * @returns {void}
   */
  function splitWords(element) {
    var words = element.textContent.trim().split(/\s+/);
    element.textContent = '';
    words.forEach(function (word, index) {
      var outer = document.createElement('span');
      var mask = document.createElement('span');
      var inner = document.createElement('span');
      outer.className = 'word';
      mask.className = 'word__mask';
      inner.className = 'word__in';
      inner.textContent = word;
      outer.style.setProperty('--i', index);
      mask.appendChild(inner);
      outer.appendChild(mask);
      element.appendChild(outer);
      if (index < words.length - 1) element.appendChild(document.createTextNode(' '));
    });
  }

  /**
   * Splits every [data-split] element once. Character indexes continue across the lines of the same
   * [data-split-group] (e.g. the two lines of the hero title animate as one sequence).
   * @returns {void}
   */
  function splitAll() {
    var counters = new Map();
    document.querySelectorAll('[data-split]').forEach(function (element) {
      if (element.getAttribute('data-split') === 'chars') {
        var group = element.closest('[data-split-group]') || element;
        counters.set(group, splitChars(element, counters.get(group) || 0));
      } else {
        splitWords(element);
      }
    });
  }

  /** Runs every scene's render() with the current scroll position. */
  function renderScenes() {
    frameRequested = false;
    var scrollY = window.scrollY;
    scenes.forEach(function (scene) {
      scene.render(scrollY, viewport);
    });
  }

  /** Schedules one render on the next animation frame (extra calls in the same frame are ignored). */
  function requestRender() {
    if (frameRequested) return;
    frameRequested = true;
    window.requestAnimationFrame(renderScenes);
  }

  /** Re-reads the viewport and every scene's layout, then renders. */
  function measureScenes() {
    viewport.width = window.innerWidth;
    viewport.height = window.innerHeight;
    scenes.forEach(function (scene) {
      if (scene.measure) scene.measure(viewport);
    });
    requestRender();
  }

  /** Debounced version of measureScenes for resize bursts. */
  function scheduleMeasure() {
    window.clearTimeout(measureTimer);
    measureTimer = window.setTimeout(measureScenes, 120);
  }

  /**
   * Registers a scroll-linked scene.
   * @param {{measure?: function(Object): void, render: function(number, Object): void}} scene
   * @returns {void}
   */
  function addScene(scene) {
    scenes.push(scene);
    if (scene.measure) scene.measure(viewport);
    requestRender();
  }

  splitAll();

  window.addEventListener('scroll', requestRender, { passive: true });
  window.addEventListener('resize', scheduleMeasure);
  window.addEventListener('load', measureScenes);
  if ('ResizeObserver' in window) new ResizeObserver(scheduleMeasure).observe(document.body);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measureScenes);

  window.Club = {
    clamp: clamp,
    lerp: lerp,
    progress: progress,
    ease: ease,
    pageTop: pageTop,
    addScene: addScene,
    refresh: measureScenes,
    viewport: viewport,
    /** @returns {boolean} Whether the visitor asked the OS to reduce motion. */
    reducedMotion: function () { return reducedQuery.matches; }
  };
})(window, document);

/**
 * intro.js — Opening sequence (about 2.5 s). Runs only when the inline head script set html.has-intro
 * (not with reduced motion and not when the page opens on a #section link).
 *   1. Loader: the letters, the script word and the meter animate in (CSS, triggered by html.intro-play).
 *   2. An arch rises from the bottom edge and widens until it opens to full screen, revealing the hero
 *      photo, which settles from 80% to 100% scale. This part is driven here, frame by frame, because
 *      the arch geometry depends on the screen size.
 *   3. The hero copy comes in (CSS, html.hero-in) and scrolling is unlocked.
 * If the browser restored a scrolled position or the hash changes, it jumps straight to the end.
 */
(function (window, document) {
  'use strict';

  var root = document.documentElement;
  if (!root.classList.contains('has-intro') || root.classList.contains('intro-done')) return;

  var Club = window.Club;
  var stage = document.querySelector('.hero__stage');
  var ring = document.querySelector('[data-intro-ring]');
  var band = document.querySelector('[data-intro-band]');
  var heroWindow = document.querySelector('[data-intro-window]');
  var media = document.querySelector('[data-intro-media]');
  var heroImage = document.querySelector('[data-hero-img]');

  var LOADER_MS = 800;  // time the loader stays on its own
  var RISE_MS = 700;    // arch climbs to near the top
  var OPEN_MS = 750;    // arch widens past the screen edges
  var finished = false;

  // The head script set fallback timers in case this file never loads; from here on intro.js is in charge.
  (window.ClubIntroSafety || []).forEach(window.clearTimeout);

  /**
   * Ends the intro: removes the frame-by-frame styles, shows the hero copy and unlocks scrolling.
   * Safe to call more than once.
   * @returns {void}
   */
  function finish() {
    if (finished) return;
    finished = true;
    [ring, band, heroWindow].forEach(function (element) {
      if (element) element.style.removeProperty('clip-path');
    });
    if (media) media.style.removeProperty('transform');
    root.classList.add('intro-play', 'intro-out', 'hero-in', 'intro-done');
    root.classList.remove('is-locked');
  }

  if (!Club || !stage || !ring || !band || !heroWindow || !media || window.scrollY > 20) {
    finish();
    return;
  }

  window.addEventListener('hashchange', finish, { once: true });

  /**
   * Resolves after a delay.
   * @param {number} ms - Delay in milliseconds.
   * @returns {Promise<void>}
   */
  function wait(ms) {
    return new Promise(function (resolve) { window.setTimeout(resolve, ms); });
  }

  /**
   * Waits for a promise but never longer than the given time; errors count as "done".
   * @param {Promise<*>} promise - Promise to wait for.
   * @param {number} ms - Maximum wait in milliseconds.
   * @returns {Promise<void>}
   */
  function upTo(promise, ms) {
    return Promise.race([promise.then(null, function () {}), wait(ms)]);
  }

  /**
   * Arch position for a moment of the animation.
   * @param {number} elapsed - Milliseconds since the arch started.
   * @param {number} width - Stage width in px.
   * @param {number} height - Stage height in px.
   * @returns {{top: number, half: number}} Top edge of the arch and half its width, in px.
   */
  function archAt(elapsed, width, height) {
    var startHalf = Club.clamp(width * 0.145, 120, 230);
    var midHalf = startHalf * 1.35;
    var midTop = height * 0.16;
    if (elapsed <= RISE_MS) {
      var rise = Club.ease.outCubic(elapsed / RISE_MS);
      return {
        top: Club.lerp(height + 8, midTop, rise),
        half: Club.lerp(startHalf, midHalf, rise)
      };
    }
    var open = Club.ease.inOutCubic(Math.min(1, (elapsed - RISE_MS) / OPEN_MS));
    return {
      top: Club.lerp(midTop, -height * 0.5, open),
      half: Club.lerp(midHalf, width * 0.82, open)
    };
  }

  /**
   * Clips an element to an arch: a rectangle from `top` to the bottom edge, `half * 2` wide, centred,
   * with a fully rounded top.
   * @param {HTMLElement} element - Layer to clip.
   * @param {number} top - Top of the arch in px.
   * @param {number} half - Half the arch width in px.
   * @param {number} width - Stage width in px.
   * @returns {void}
   */
  function clipArch(element, top, half, width) {
    var side = width / 2 - half;
    var radius = Math.max(0, half);
    element.style.clipPath = 'inset(' + top.toFixed(1) + 'px ' + side.toFixed(1) + 'px 0px round ' +
      radius.toFixed(1) + 'px ' + radius.toFixed(1) + 'px 0px 0px)';
  }

  /** Animates the arch, then hands over to finish(). */
  function runArch() {
    if (finished) return;
    var start = window.performance.now();
    var copyShown = false;

    /**
     * Draws one frame of the arch.
     * @param {number} now - Timestamp from requestAnimationFrame.
     * @returns {void}
     */
    function frame(now) {
      if (finished) return;
      var elapsed = now - start;
      var width = stage.clientWidth;
      var height = stage.clientHeight;
      var bandWidth = Club.clamp(width * 0.02, 16, 28);
      var arch = archAt(elapsed, width, height);

      // Outline (1px light ring), plum band, then the photo window inside it
      clipArch(ring, arch.top, arch.half, width);
      clipArch(band, arch.top + 1, arch.half - 1, width);
      clipArch(heroWindow, arch.top + bandWidth, arch.half - bandWidth, width);

      if (elapsed > RISE_MS) {
        var settle = Club.ease.inOutCubic(Math.min(1, (elapsed - RISE_MS) / OPEN_MS));
        media.style.transform = 'translate3d(0,' + (-20 * (1 - settle)).toFixed(2) + '%,0) scale(' +
          (0.8 + 0.2 * settle).toFixed(4) + ')';
        if (!copyShown) {
          copyShown = true;
          root.classList.add('intro-out', 'hero-in');
        }
      }

      if (elapsed < RISE_MS + OPEN_MS) {
        window.requestAnimationFrame(frame);
      } else {
        finish();
      }
    }

    window.requestAnimationFrame(frame);
  }

  var fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  // A failed decode (missing or broken file) must not stop the intro, so it resolves either way
  var imageReady = heroImage && heroImage.decode ? heroImage.decode().catch(function () {}) : Promise.resolve();

  upTo(fontsReady, 900)
    .then(function () {
      root.classList.add('intro-play');
      return Promise.all([wait(LOADER_MS), upTo(imageReady, 1800)]);
    })
    .then(runArch);
})(window, document);

/**
 * reveal.js — Entrance animations that play the first time an element scrolls into view
 * (html.js scopes the hidden states in styles.css; this file only adds .is-in):
 *   [data-reveal]          fades and rises; [data-reveal="mask"] slides its child up out of a mask
 *   [data-split="words"]   words slide up one after another (split by core.js)
 *   [data-wipe]            handwritten words are wiped in from left to right
 * It also adds the small "+" marks after the last word of each line of [data-plus] headings,
 * recalculated when the width changes because line breaks move.
 * Hero and "Tu primera clase" titles are animated by intro.js and pasos.js instead.
 */
(function (window, document) {
  'use strict';

  var Club = window.Club;
  var targets = Array.prototype.slice.call(
    document.querySelectorAll('[data-reveal], [data-split="words"]:not(.dest__name), [data-wipe]')
  );
  var plusHeadings = Array.prototype.slice.call(document.querySelectorAll('[data-plus]'));
  var lastWidth = window.innerWidth;
  var resizeTimer = null;

  /**
   * Appends a "+" mark to the last word of every rendered line of a split heading.
   * @param {Element} heading - Heading already split into .word elements.
   * @returns {void}
   */
  function addPlusMarks(heading) {
    heading.querySelectorAll('.word__plus').forEach(function (mark) { mark.remove(); });
    var words = heading.querySelectorAll('.word');
    for (var i = 0; i < words.length; i += 1) {
      var isLineEnd = i === words.length - 1 || words[i + 1].offsetTop > words[i].offsetTop + 2;
      if (!isLineEnd) continue;
      var mark = document.createElement('span');
      var inner = document.createElement('span');
      var sup = document.createElement('sup');
      mark.className = 'word__plus';
      mark.setAttribute('aria-hidden', 'true');
      inner.className = 'word__plus-in';
      sup.textContent = '+';
      inner.appendChild(sup);
      mark.appendChild(inner);
      words[i].appendChild(mark);
    }
  }

  /**
   * Marks an element as revealed.
   * @param {Element} element - Element to reveal.
   * @returns {void}
   */
  function show(element) {
    element.classList.add('is-in');
  }

  plusHeadings.forEach(addPlusMarks);
  if (document.fonts && document.fonts.ready) {
    // Line breaks change once the web fonts arrive
    document.fonts.ready.then(function () { plusHeadings.forEach(addPlusMarks); });
  }

  window.addEventListener('resize', function () {
    if (window.innerWidth === lastWidth) return; // mobile bars hiding only change the height
    lastWidth = window.innerWidth;
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(function () { plusHeadings.forEach(addPlusMarks); }, 150);
  });

  var reduced = Club ? Club.reducedMotion() : false;
  if (reduced || !('IntersectionObserver' in window)) {
    targets.forEach(show);
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      show(entry.target);
      observer.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0 });

  targets.forEach(function (target) {
    observer.observe(target);
  });
})(window, document);

/**
 * scroll-effects.js — Small scroll-linked effects, registered as scenes on window.Club:
 *   - Nav progress: the vertical line fills and the number counts 00 → 100 with the page.
 *   - Hero parallax: the copy moves up twice as fast as the page, the photo drifts up 8%.
 *   - Benefits (.quote): each one goes from 20% to full opacity as it reaches the middle of the screen.
 *   - [data-draw] hairlines draw themselves downwards while they cross the screen.
 *   - Call to action: the pinned photo zooms out from 115% to 100% while the section passes.
 *   - [data-spin] logo spirals turn two full turns over the length of the page.
 */
(function (window, document) {
  'use strict';

  var Club = window.Club;
  if (!Club) return;
  var reduced = Club.reducedMotion();

  /* ---- Logo spiral ---- */
  var spirals = Array.prototype.slice.call(document.querySelectorAll('[data-spin]'));
  if (spirals.length && !reduced) {
    var spinRange = 1;
    Club.addScene({
      measure: function (viewport) {
        spinRange = Math.max(1, document.documentElement.scrollHeight - viewport.height);
      },
      render: function (scrollY) {
        var turn = 'rotate(' + (Club.clamp(scrollY / spinRange, 0, 1) * 720).toFixed(2) + 'deg)';
        spirals.forEach(function (spiral) { spiral.style.transform = turn; });
      }
    });
  }

  /* ---- Nav progress ---- */
  var progressFill = document.querySelector('[data-progress-fill]');
  var progressValue = document.querySelector('[data-progress-value]');
  if (progressFill && progressValue) {
    var maxScroll = 1;
    var lastLabel = '';
    Club.addScene({
      measure: function (viewport) {
        maxScroll = Math.max(1, document.documentElement.scrollHeight - viewport.height);
      },
      render: function (scrollY) {
        var amount = Club.clamp(scrollY / maxScroll, 0, 1);
        var percent = Math.round(amount * 100);
        var label = percent < 10 ? '0' + percent : String(percent);
        progressFill.style.transform = 'scaleY(' + amount.toFixed(4) + ')';
        if (label !== lastLabel) {
          progressValue.textContent = label;
          lastLabel = label;
        }
      }
    });
  }

  /* ---- Hero parallax ---- */
  var heroImage = document.querySelector('[data-hero-img]');
  var heroContent = document.querySelector('[data-hero-content]');
  if (heroImage && heroContent && !reduced) {
    var lastHeroScroll = -1;
    Club.addScene({
      render: function (scrollY, viewport) {
        // Once a screen has passed the hero is fully covered, so the values stop changing
        var distance = Math.min(scrollY, viewport.height);
        if (distance === lastHeroScroll) return;
        lastHeroScroll = distance;
        var imageShift = -8 * Club.clamp(distance / (viewport.height * 0.5), 0, 1);
        var copyShift = -Math.min(distance * 2, viewport.height * 0.8);
        heroImage.style.transform = 'translate3d(0,' + imageShift.toFixed(3) + '%,0)';
        heroContent.style.transform = 'translate3d(0,' + copyShift.toFixed(1) + 'px,0)';
      }
    });
  }

  /* ---- Guest quotes fade in ---- */
  var quotes = Array.prototype.slice.call(document.querySelectorAll('.quote')).map(function (figure) {
    return { figure: figure, inner: figure.querySelector('[data-quote]'), top: 0 };
  });
  if (quotes.length) {
    Club.addScene({
      measure: function () {
        quotes.forEach(function (quote) { quote.top = Club.pageTop(quote.figure); });
      },
      render: function (scrollY, viewport) {
        quotes.forEach(function (quote) {
          // 0 when the quote's screen starts entering at the bottom, 1 when it fills the screen
          var amount = Club.progress(scrollY, quote.top - viewport.height, quote.top);
          quote.inner.style.opacity = (0.2 + 0.8 * amount).toFixed(3);
        });
      }
    });
  }

  /* ---- Hairlines ---- */
  var lines = Array.prototype.slice.call(document.querySelectorAll('[data-draw]')).map(function (line) {
    return { line: line, fill: line.querySelector('.draw-line__fill'), top: 0 };
  }).filter(function (item) { return item.fill; });
  if (lines.length) {
    Club.addScene({
      measure: function () {
        lines.forEach(function (item) { item.top = Club.pageTop(item.line); });
      },
      render: function (scrollY, viewport) {
        lines.forEach(function (item) {
          var screenTop = item.top - scrollY;
          var amount = reduced ? 1 : Club.progress(viewport.height * 0.8 - screenTop, 0, viewport.height * 0.55);
          item.fill.style.transform = 'scaleY(' + amount.toFixed(3) + ')';
        });
      }
    });
  }

  /* ---- Call to action zoom ---- */
  var cta = document.querySelector('.cta');
  var ctaImage = document.querySelector('[data-cta-img]');
  if (cta && ctaImage) {
    if (reduced) {
      ctaImage.style.transform = 'none';
    } else {
      var ctaTop = 0;
      var ctaHeight = 1;
      Club.addScene({
        measure: function () {
          ctaTop = Club.pageTop(cta);
          ctaHeight = Math.max(1, cta.offsetHeight);
        },
        render: function (scrollY, viewport) {
          var amount = Club.progress(scrollY, ctaTop - viewport.height, ctaTop + ctaHeight - viewport.height);
          ctaImage.style.transform = 'scale(' + (1.15 - 0.15 * amount).toFixed(4) + ')';
        }
      });
    }
  }
})(window, document);

/**
 * pasos.js — "Tu primera clase" pinned scene ([data-dest]), one photo per step.
 *   - As the section scrolls in, the first photo opens from an arch to full screen.
 *   - While the stage is pinned, every following photo wipes up over the previous one: its layer slides
 *     up while the inner wrapper slides down by the same amount, so the photo itself stays still.
 *   - Each photo zooms out slowly while it is on screen.
 *   - The title swaps to the place whose photo covers more than half of the screen
 *     (.is-current; earlier places get .is-above so their words leave upwards).
 * Scroll distance per place comes from the CSS (--count on the track, 65% of a screen each).
 */
(function (window, document) {
  'use strict';

  var Club = window.Club;
  var track = document.querySelector('[data-dest]');
  if (!Club || !track) return;

  var stage = track.querySelector('.dest__stage');
  var layers = Array.prototype.slice.call(track.querySelectorAll('[data-dest-layer]')).map(function (layer) {
    return {
      layer: layer,
      shift: layer.querySelector('[data-dest-shift]'),
      zoom: layer.querySelector('[data-dest-zoom]')
    };
  });
  var items = Array.prototype.slice.call(track.querySelectorAll('[data-dest-item]'));
  var count = layers.length;
  var reduced = Club.reducedMotion();
  var trackTop = 0;
  var trackHeight = 1;
  var pinnedDistance = 1;
  var currentIndex = -1;

  if (!stage || !count) return;

  /**
   * Shows the title of one place and moves the others out of view.
   * @param {number} index - Index of the place to show.
   * @returns {void}
   */
  function setCurrent(index) {
    if (index === currentIndex) return;
    currentIndex = index;
    items.forEach(function (item, i) {
      item.classList.toggle('is-current', i === index);
      item.classList.toggle('is-above', i < index);
    });
  }

  /**
   * Applies the slow zoom-out of one photo.
   * @param {HTMLElement} zoom - The [data-dest-zoom] wrapper.
   * @param {number} scale - Scale factor.
   * @param {number} shift - Vertical offset in percent.
   * @returns {void}
   */
  function setZoom(zoom, scale, shift) {
    if (reduced) {
      zoom.style.transform = 'none';
      return;
    }
    zoom.style.transform = 'translate3d(0,' + shift.toFixed(3) + '%,0) scale(' + scale.toFixed(4) + ')';
  }

  setCurrent(0);

  Club.addScene({
    measure: function () {
      trackTop = Club.pageTop(track);
      trackHeight = track.offsetHeight;
      pinnedDistance = Math.max(1, trackHeight - stage.offsetHeight);
    },
    render: function (scrollY, viewport) {
      // Nothing to update while the section is far away
      if (scrollY < trackTop - viewport.height * 1.5 || scrollY > trackTop + trackHeight + viewport.height) return;

      var segment = pinnedDistance / count;
      var position = (scrollY - trackTop) / segment; // places scrolled while pinned (negative before)
      var opening = Club.progress(scrollY, trackTop - viewport.height, trackTop);
      var shown = 0;

      // First photo: arch opening before the pin, then a slow zoom-out
      var first = layers[0];
      if (opening < 1) {
        first.layer.style.clipPath = 'inset(' + Club.lerp(38, -45, opening).toFixed(2) + '% ' +
          Club.lerp(24, -45, opening).toFixed(2) + '% 0% round 9999px 9999px 0px 0px)';
      } else {
        first.layer.style.clipPath = 'none';
      }
      if (position <= 0) {
        setZoom(first.zoom, Club.lerp(1.32, 1.18, opening), 3);
      } else {
        var firstZoom = Club.clamp(position / 0.9, 0, 1);
        setZoom(first.zoom, Club.lerp(1.18, 1.08, firstZoom), Club.lerp(3, -3, firstZoom));
      }

      // Following photos: wipe in during 80% of their segment, zoom out until the next one has covered them
      for (var k = 1; k < count; k += 1) {
        var start = k - 1 + 0.1;
        var wipe = Club.clamp((position - start) / 0.8, 0, 1);
        var zoomLength = k === count - 1 ? count - start : 1.8;
        var zoomAmount = Club.clamp((position - start) / zoomLength, 0, 1);
        var offset = ((1 - wipe) * 100).toFixed(3);
        layers[k].layer.style.transform = 'translate3d(0,' + offset + '%,0)';
        layers[k].shift.style.transform = 'translate3d(0,-' + offset + '%,0)';
        setZoom(layers[k].zoom, Club.lerp(1.18, 1.08, zoomAmount), Club.lerp(3, -3, zoomAmount));
        if (wipe >= 0.5) shown = k;
      }

      setCurrent(shown);
    }
  });
})(window, document);

/**
 * estudio.js — Scroll scenes of "El estudio" section.
 *   1. Window merge ([data-merge], 1024px and up): one photo seen through two offset windows. While
 *      the stage is pinned the windows line up side by side (55%), open to full screen (80%), the
 *      title rises and the studio note fades in and out again. Below 1024px, or with reduced
 *      motion, the CSS shows the plain photo and this scene clears its inline styles.
 *   2. Framed slider ([data-gallery]): every photo opens from an arch while the slider enters the
 *      screen and keeps zooming out gently until it leaves. Values go to CSS variables on the slider.
 */
(function (window, document) {
  'use strict';

  var Club = window.Club;
  if (!Club) return;
  var reduced = Club.reducedMotion();
  var desktopQuery = window.matchMedia('(min-width: 1024px)');

  /* ---- 1. Window merge ---- */
  var merge = document.querySelector('[data-merge]');
  if (merge) {
    var stage = merge.querySelector('.merge__stage');
    var windowA = merge.querySelector('[data-merge-a]');
    var windowB = merge.querySelector('[data-merge-b]');
    var images = Array.prototype.slice.call(merge.querySelectorAll('[data-merge-img]'));
    var seam = merge.querySelector('[data-merge-seam]');
    var shade = merge.querySelector('[data-merge-shade]');
    var title = merge.querySelector('[data-merge-title]');
    var quote = merge.querySelector('[data-merge-quote]');
    var animated = [windowA, windowB, seam, shade, title, quote].concat(images);
    var mergeTop = 0;
    var mergeRange = 1;
    var active = false;

    /**
     * Removes every inline style so the CSS default for the current breakpoint applies.
     * @returns {void}
     */
    var clearMerge = function () {
      animated.forEach(function (element) {
        if (element) element.removeAttribute('style');
      });
    };

    /**
     * Shows the finished state (used with reduced motion on desktop).
     * @returns {void}
     */
    var showMerged = function () {
      windowA.style.clipPath = 'none';
      windowB.style.clipPath = 'none';
      images.forEach(function (image) { image.style.transform = 'none'; });
      shade.style.opacity = '1';
      title.style.transform = 'none';
      quote.style.opacity = '1';
      quote.style.transform = 'none';
    };

    Club.addScene({
      measure: function () {
        var wasActive = active;
        active = desktopQuery.matches;
        if (!active) {
          if (wasActive) clearMerge();
          return;
        }
        if (reduced) {
          showMerged();
          active = false;
          return;
        }
        mergeTop = Club.pageTop(merge);
        mergeRange = Math.max(1, merge.offsetHeight - stage.offsetHeight);
      },
      render: function (scrollY, viewport) {
        if (!active) return;
        if (scrollY < mergeTop - viewport.height * 1.5 || scrollY > mergeTop + mergeRange + viewport.height) return;

        var amount = Club.progress(scrollY, mergeTop, mergeTop + mergeRange);
        var align = Club.progress(amount, 0, 0.55);   // windows line up side by side
        var open = Club.progress(amount, 0.55, 0.8);  // windows grow to full screen
        var keep = 1 - open;
        var top = Club.lerp(10, 18.5, align) * keep;
        var right = Club.lerp(56, 50, align) * keep;
        var bottom = Club.lerp(45, 18.5, align) * keep;
        var left = keep;

        windowA.style.clipPath = 'inset(' + top.toFixed(2) + '% ' + right.toFixed(2) + '% ' + bottom.toFixed(2) + '% ' + left.toFixed(2) + '%)';
        windowB.style.clipPath = 'inset(' + bottom.toFixed(2) + '% ' + left.toFixed(2) + '% ' + top.toFixed(2) + '% ' + right.toFixed(2) + '%)';

        var scale = (1.12 - 0.12 * Club.progress(amount, 0, 0.8)).toFixed(4);
        images.forEach(function (image) { image.style.transform = 'scale(' + scale + ')'; });

        // Thin seam where the two windows meet, visible only around the moment they touch
        var seamOpacity = amount < 0.55 ? Club.progress(amount, 0.45, 0.55) : 1 - Club.progress(amount, 0.55, 0.62);
        seam.style.opacity = seamOpacity.toFixed(3);

        shade.style.opacity = (Club.progress(amount, 0.55, 0.8) * (1 - Club.progress(amount, 0.8, 1))).toFixed(3);

        var rise = Club.ease.outCubic(Club.progress(amount, 0.58, 0.76));
        title.style.transform = 'translate3d(0,' + (105 * (1 - rise)).toFixed(2) + '%,0)';

        var quoteIn = Club.progress(amount, 0.72, 0.85);
        var quoteOut = Club.progress(amount, 0.86, 1);
        quote.style.opacity = (quoteIn * (1 - quoteOut)).toFixed(3);
        quote.style.transform = 'translate3d(0,' + (24 * (1 - quoteIn)).toFixed(2) + 'px,0)';
      }
    });

    desktopQuery.addEventListener('change', Club.refresh);
  }

  /* ---- 2. Framed slider: arch opening + zoom ---- */
  var gallery = document.querySelector('[data-gallery]');
  var galleryViewport = gallery && gallery.querySelector('.slider__viewport');
  var galleryPhoto = gallery && gallery.querySelector('.gallery__photo');
  if (gallery && galleryViewport && galleryPhoto) {
    if (reduced) {
      gallery.style.setProperty('--arch-top', '-45%');
      gallery.style.setProperty('--arch-side', '-45%');
      gallery.style.setProperty('--zoom', '1');
      gallery.style.setProperty('--shift', '0%');
      return;
    }

    var galleryTop = 0;
    var photoHeight = 1;
    Club.addScene({
      measure: function () {
        galleryTop = Club.pageTop(galleryViewport);
        photoHeight = galleryPhoto.offsetHeight;
      },
      render: function (scrollY, viewport) {
        var entered = viewport.height - (galleryTop - scrollY); // px of the slider above the bottom edge
        if (entered < -viewport.height || entered > viewport.height + photoHeight * 2) return;
        var opening = Club.progress(entered, 0, viewport.height * 0.8);
        var passing = Club.progress(entered, 0, viewport.height + photoHeight);
        gallery.style.setProperty('--arch-top', Club.lerp(38, -45, opening).toFixed(2) + '%');
        gallery.style.setProperty('--arch-side', Club.lerp(24, -45, opening).toFixed(2) + '%');
        gallery.style.setProperty('--zoom', (1.2 - 0.2 * Club.ease.outQuad(passing)).toFixed(4));
        gallery.style.setProperty('--shift', Club.lerp(-4, 4, passing).toFixed(3) + '%');
      }
    });
  }
})(window, document);

/**
 * sliders.js — Carousels marked with [data-slider].
 *   data-slider="fade"    slides stacked on top of each other, cross-fade (about photos)
 *   data-slider="slide"   horizontal track; two clones on each side make it loop endlessly
 *                         (houses, gallery). Slide width comes from the CSS variable --basis
 *                         (percent of the viewport, default 100); narrower slides are centred.
 *   data-autoplay="ms"    optional timer. The [data-slider-bar] fill animates as the countdown and
 *                         pauses while the slider is hovered, focused, off screen or the tab is hidden.
 *                         Disabled with reduced motion.
 * Controls: [data-slider-prev], [data-slider-next], [data-slider-current] and [data-slider-total]
 * (both filled in here), plus swipe on touch screens.
 * Hidden slides get aria-hidden and inert so their links can't be reached with the keyboard.
 */
(function (window, document) {
  'use strict';

  var CLONES_PER_SIDE = 2;
  var SWIPE_MIN_PX = 40;

  /**
   * Copies a slide for the looping edges, without ids or slide semantics.
   * @param {HTMLElement} slide - Original slide.
   * @returns {HTMLElement} The clone.
   */
  function makeClone(slide) {
    var clone = slide.cloneNode(true);
    ['data-slide', 'role', 'aria-roledescription', 'aria-label', 'id'].forEach(function (name) {
      clone.removeAttribute(name);
    });
    clone.querySelectorAll('[id]').forEach(function (element) { element.removeAttribute('id'); });
    clone.setAttribute('aria-hidden', 'true');
    clone.setAttribute('inert', '');
    clone.classList.add('is-clone');
    return clone;
  }

  /**
   * Turns one [data-slider] element into a working carousel.
   * @param {HTMLElement} root - The slider element.
   * @returns {void}
   */
  function createSlider(root) {
    var slides = Array.prototype.slice.call(root.querySelectorAll('[data-slide]'));
    var count = slides.length;
    if (count < 2) return;

    var mode = root.getAttribute('data-slider') === 'fade' ? 'fade' : 'slide';
    var track = root.querySelector('.slider__track');
    var swipeArea = root.querySelector('.slider__viewport') || slides[0].parentElement;
    var prevButton = root.querySelector('[data-slider-prev]');
    var nextButton = root.querySelector('[data-slider-next]');
    var currentLabel = root.querySelector('[data-slider-current]');
    var totalLabel = root.querySelector('[data-slider-total]');
    var bar = root.querySelector('[data-slider-bar]');
    var reduced = window.Club ? window.Club.reducedMotion() : false;
    var autoplay = reduced ? 0 : parseInt(root.getAttribute('data-autoplay'), 10) || 0;
    var current = 0;
    var position = 0;
    var items = slides;
    var clonesPerSide = Math.min(CLONES_PER_SIDE, count);
    var pauseState = { inView: false, hover: false, focus: false };
    var swipeStart = null;

    if (mode === 'slide' && !track) return;

    /**
     * Reads the slide width (percent of the viewport) from the CSS.
     * @returns {number} Width in percent.
     */
    function readBasis() {
      var value = parseFloat(window.getComputedStyle(root).getPropertyValue('--basis'));
      return value > 0 ? value : 100;
    }

    /**
     * Writes the track offset and marks the slide at the current position as active.
     * @param {number} offset - Horizontal offset in percent of the viewport.
     * @param {boolean} animate - false jumps instantly (no transition on the track or inside it).
     * @returns {void}
     */
    function setTrack(offset, animate) {
      if (!animate) track.classList.add('is-snapping');
      track.style.transform = 'translate3d(' + offset.toFixed(4) + '%,0,0)';
      items.forEach(function (item, index) {
        item.classList.toggle('is-active', index === position);
      });
      if (!animate) {
        void track.offsetWidth; // apply the jump before transitions come back
        track.classList.remove('is-snapping');
      }
    }

    /**
     * Moves the track to the current position (narrower slides stay centred).
     * @param {boolean} animate - false jumps instantly.
     * @returns {void}
     */
    function placeTrack(animate) {
      var basis = readBasis();
      setTrack((100 - basis) / 2 - position * basis, animate);
    }

    /** If the track is resting on a clone, jumps to the matching real slide (looks identical). */
    function leaveClone() {
      var realPosition = clonesPerSide + current;
      if (position === realPosition) return;
      position = realPosition;
      placeTrack(false);
    }

    /**
     * Renumbers the track by a whole loop (±count slides) without any visible movement, even in the
     * middle of a transition: the on-screen offset is read and shifted by exactly one loop.
     * Used when fast repeated clicks would otherwise run past the last clone.
     * @param {number} delta - Slides to add to the position (+count or -count).
     * @returns {void}
     */
    function shiftByLoop(delta) {
      var matrix = new DOMMatrixReadOnly(window.getComputedStyle(track).transform);
      var onScreen = track.offsetWidth ? (matrix.m41 / track.offsetWidth) * 100 : 0;
      position += delta;
      setTrack(onScreen - delta * readBasis(), false);
    }

    /**
     * Cross-fades from the current slide to another one.
     * @param {number} next - Index of the slide to show.
     * @returns {void}
     */
    function fadeTo(next) {
      var leaving = slides[current];
      leaving.classList.remove('is-active');
      leaving.classList.add('is-leaving');
      slides[next].classList.remove('is-leaving');
      slides[next].classList.add('is-active');
      window.setTimeout(function () {
        if (!leaving.classList.contains('is-active')) leaving.classList.remove('is-leaving');
      }, 1100);
    }

    /** Updates the counter and hides inactive slides from assistive technology. */
    function updateState() {
      if (currentLabel) currentLabel.textContent = String(current + 1);
      slides.forEach(function (slide, index) {
        var hidden = index !== current;
        slide.setAttribute('aria-hidden', hidden ? 'true' : 'false');
        if (hidden) slide.setAttribute('inert', '');
        else slide.removeAttribute('inert');
      });
    }

    /** Restarts the autoplay countdown (the bar animation drives the timing). */
    function restartTimer() {
      if (!autoplay || !bar) return;
      root.classList.remove('is-playing');
      void bar.offsetWidth; // restart the CSS animation
      root.classList.add('is-playing');
    }

    /** Pauses or resumes the countdown according to visibility, hover and focus. */
    function updatePause() {
      var paused = !pauseState.inView || pauseState.hover || pauseState.focus || document.hidden;
      root.classList.toggle('is-paused', paused);
    }

    /**
     * Moves one or more slides forward or back, looping at the ends.
     * @param {number} step - +1 for next, -1 for previous.
     * @returns {void}
     */
    function go(step) {
      var next = (current + step + count) % count;
      if (mode === 'slide') {
        var target = position + step;
        if (target < 0 || target > items.length - 1) {
          shiftByLoop(target < 0 ? count : -count); // never run out of clones on fast repeated clicks
          target = position + step;
        }
        position = target;
        current = next;
        placeTrack(true);
      } else {
        fadeTo(next);
        current = next;
      }
      updateState();
      restartTimer();
    }

    // Build the looping track
    if (mode === 'slide') {
      var before = slides.slice(count - clonesPerSide).map(makeClone);
      var after = slides.slice(0, clonesPerSide).map(makeClone);
      before.forEach(function (clone) { track.insertBefore(clone, slides[0]); });
      after.forEach(function (clone) { track.appendChild(clone); });
      items = before.concat(slides, after);
      position = clonesPerSide;
      placeTrack(false);
      track.addEventListener('transitionend', function (event) {
        if (event.target === track && event.propertyName === 'transform') leaveClone();
      });
      window.addEventListener('resize', function () { placeTrack(false); });
    }

    if (prevButton) prevButton.addEventListener('click', function () { go(-1); });
    if (nextButton) nextButton.addEventListener('click', function () { go(1); });

    // Swipe (touch and pen only; mouse users have the buttons)
    swipeArea.addEventListener('pointerdown', function (event) {
      if (event.pointerType === 'mouse') return;
      swipeStart = { x: event.clientX, y: event.clientY };
    });
    swipeArea.addEventListener('pointerup', function (event) {
      if (!swipeStart) return;
      var dx = event.clientX - swipeStart.x;
      var dy = event.clientY - swipeStart.y;
      swipeStart = null;
      if (Math.abs(dx) > SWIPE_MIN_PX && Math.abs(dx) > Math.abs(dy)) go(dx < 0 ? 1 : -1);
    });
    swipeArea.addEventListener('pointercancel', function () { swipeStart = null; });

    if (totalLabel) totalLabel.textContent = String(count);
    updateState();

    if (autoplay && bar) {
      root.style.setProperty('--autoplay', autoplay + 'ms');
      bar.addEventListener('animationend', function () { go(1); });
      root.addEventListener('mouseenter', function () { pauseState.hover = true; updatePause(); });
      root.addEventListener('mouseleave', function () { pauseState.hover = false; updatePause(); });
      root.addEventListener('focusin', function () { pauseState.focus = true; updatePause(); });
      root.addEventListener('focusout', function (event) {
        pauseState.focus = root.contains(event.relatedTarget);
        updatePause();
      });
      document.addEventListener('visibilitychange', updatePause);
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          pauseState.inView = entries[0].isIntersecting;
          updatePause();
        }, { threshold: 0.3 }).observe(root);
      } else {
        pauseState.inView = true;
      }
      updatePause();
      restartTimer();
    }
  }

  document.querySelectorAll('[data-slider]').forEach(createSlider);
})(window, document);

/**
 * footer-year.js — Writes the current year (UTC) into every [data-year] element,
 * so the copyright line never goes stale.
 */
(function (document) {
  'use strict';

  var year = String(new Date().getUTCFullYear());
  document.querySelectorAll('[data-year]').forEach(function (element) {
    element.textContent = year;
  });
})(document);
