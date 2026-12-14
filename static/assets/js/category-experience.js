/* Reuse server-rendered content; normal URLs and tables remain the no-JS fallback. */
(function () {
    'use strict';
    var phone = window.matchMedia('(max-width: 736px)');
    var helps = Array.from(document.querySelectorAll('details.category-help'));

    function applyLayout() {
        helps.forEach(function (details) { details.open = !phone.matches; });
    }
    applyLayout();
    phone.addEventListener('change', applyLayout);

    // Opening a direct anchor inside a help panel must reveal its target.
    function revealHelpTarget() {
        if (!location.hash) return;
        var target;
        try { target = document.getElementById(decodeURIComponent(location.hash.slice(1))); }
        catch (error) { return; }
        if (!target) return;
        for (var parent = target.parentElement; parent; parent = parent.parentElement) {
            if (parent.matches('details.category-help')) parent.open = true;
        }
    }
    revealHelpTarget();
    window.addEventListener('hashchange', revealHelpTarget);

    document.querySelectorAll('[data-unified-comparison-scroll]').forEach(function (scroll) {
        var hint = scroll.previousElementSibling;
        if (!hint || !hint.classList.contains('unified-comparison-hint')) hint = null;
        var hintPending = false;
        function updateScrollHint() {
            hintPending = false;
            var overflow = scroll.scrollWidth > scroll.clientWidth + 1;
            if (hint) {
                if (hint.hidden !== !overflow) hint.hidden = !overflow;
                if (overflow) scroll.setAttribute('aria-describedby', hint.id);
                else scroll.removeAttribute('aria-describedby');
            }
        }
        function scheduleScrollHint() {
            if (!hintPending) {
                hintPending = true;
                requestAnimationFrame(updateScrollHint);
            }
        }
        scroll.addEventListener('keydown', function (event) {
            if (event.target !== scroll || (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft')) return;
            if (scroll.scrollWidth <= scroll.clientWidth) return;
            event.preventDefault();
            scroll.scrollLeft += event.key === 'ArrowRight' ? 96 : -96;
        });
        if ('ResizeObserver' in window) new ResizeObserver(scheduleScrollHint).observe(scroll);
        window.addEventListener('resize', scheduleScrollHint);
        updateScrollHint();
    });
})();
