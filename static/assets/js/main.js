/*
	Editorial by Pixelarity
	pixelarity.com | hello@pixelarity.com
	License: pixelarity.com/license
*/

(function($) {

	var	$window = $(window),
		$head = $('head'),
		$body = $('body');

	// Breakpoints.
		breakpoints({
			xlarge:   [ '1281px',  '1680px' ],
			large:    [ '981px',   '1280px' ],
			medium:   [ '737px',   '980px'  ],
			small:    [ '481px',   '736px'  ],
			xsmall:   [ '361px',   '480px'  ],
			xxsmall:  [ null,      '360px'  ],
			'xlarge-to-max':    '(min-width: 1681px)',
			'small-to-xlarge':  '(min-width: 481px) and (max-width: 1680px)'
		});

	// Stops animations/transitions until the page has ...

		// ... loaded.
			$window.on('load', function() {
				window.setTimeout(function() {
					$body.removeClass('is-preload');
				}, 100);
			});

		// ... stopped resizing.
			var resizeTimeout;

			$window.on('resize', function() {

				// Mark as resizing.
					$body.addClass('is-resizing');

				// Unmark after delay.
					clearTimeout(resizeTimeout);

					resizeTimeout = setTimeout(function() {
						$body.removeClass('is-resizing');
					}, 100);

			});

	// Fixes.

		// Object fit images.
			if (!browser.canUse('object-fit')
			||	browser.name == 'safari')
				$('.image.object').each(function() {

					var $this = $(this),
						$img = $this.children('img');

					// Hide original image.
						$img.css('opacity', '0');

					// Set background.
						$this
							.css('background-image', 'url("' + $img.attr('src') + '")')
							.css('background-size', $img.css('object-fit') ? $img.css('object-fit') : 'cover')
							.css('background-position', $img.css('object-position') ? $img.css('object-position') : 'center');

				});

	// Sidebar.
		var $sidebar = $('#sidebar'),
$sidebar_inner = $sidebar.children('.inner'),
navigationState = window.navigationState;

function restoreSubmenus(desktop) {
['pannen', 'keukenapparatuur'].forEach(function(key) {
var open = desktop && navigationState && navigationState.get(key);
$('#menu button[aria-controls="menu-' + key + '"]')
.toggleClass('active', !!open).attr('aria-expanded', String(!!open))
.next('ul').prop('inert', !open);
});
}

		// Inactive by default on <= large.
			breakpoints.on('<=large', function() {
				$sidebar.addClass('inactive');
restoreSubmenus(false);
if ($toggle) syncSidebar();
			});

			breakpoints.on('>large', function() {
$sidebar.toggleClass('inactive', !!navigationState && !navigationState.get('sidebar'));
restoreSubmenus(true);
if (navigationState) $sidebar_inner[0].scrollTop = navigationState.getScroll();
if ($toggle) syncSidebar();
			});

		// Hack: Workaround for Chrome/Android scrollbar position bug.
			if (browser.os == 'android'
			&&	browser.name == 'chrome')
				$('<style>#sidebar .inner::-webkit-scrollbar { display: none; }</style>')
					.appendTo($head);

		// Toggle.
var $toggle = $('<button type="button" class="toggle" aria-controls="sidebar" aria-expanded="false" aria-label="Menu openen">Menu</button>')
				.appendTo($sidebar)
				.on('click', function(event) {

					// Prevent default.
						event.preventDefault();
						event.stopPropagation();

					// Toggle.
setSidebar($sidebar.hasClass('inactive'), true);

				});

function syncSidebar() {
var overlay = breakpoints.active('<=large');
var open = !$sidebar.hasClass('inactive');
var restoreFocus = !open && $sidebar_inner[0].contains(document.activeElement);
$sidebar_inner.prop('inert', !open);
$toggle.attr('aria-expanded', String(open))
.attr('aria-label', open ? 'Menu sluiten' : 'Menu openen');
// The overlay must not leave keyboard focus on covered page controls.
$('#main').prop('inert', overlay && open);
$body.toggleClass('menu-open', overlay && open);
if (restoreFocus) $toggle.trigger('focus');
}

function setSidebar(open, moveFocus) {
$sidebar.toggleClass('inactive', !open);
if (breakpoints.active('>large') && navigationState)
navigationState.set('sidebar', open);
syncSidebar();
if (moveFocus && open)
$sidebar_inner.find('a, button').filter(':visible').first().trigger('focus');
else if (!open && $sidebar[0].contains(document.activeElement))
$toggle.trigger('focus');
}
syncSidebar();

$sidebar.on('keydown', function(event) {
if (event.key === 'Escape' && !$sidebar.hasClass('inactive')) {
event.preventDefault();
setSidebar(false, false);
}
if (event.key !== 'Tab' || !breakpoints.active('<=large') || $sidebar.hasClass('inactive')) return;
var controls = $sidebar.find('a, button').filter(function() {
return $(this).is(':visible') && !this.closest('[inert]');
}).toArray();
var first = controls[0], last = controls[controls.length - 1];
if (event.shiftKey && document.activeElement === first) {
event.preventDefault(); last.focus();
} else if (!event.shiftKey && document.activeElement === last) {
event.preventDefault(); first.focus();
}
});

		// Events.

			// Link clicks.
				$sidebar.on('click', 'a', function(event) {

					// >large? Bail.
						if (breakpoints.active('>large'))
							return;

					// Vars.
						var $a = $(this),
							href = $a.attr('href'),
							target = $a.attr('target');

					// Prevent default.
						event.preventDefault();
						event.stopPropagation();

					// Check URL.
						if (!href || href == '#' || href == '')
							return;

					// Hide sidebar.
setSidebar(false, false);

					// Redirect to href.
						setTimeout(function() {

							if (target == '_blank')
								window.open(href);
							else
								window.location.href = href;

						}, 500);

				});

			// Prevent certain events inside the panel from bubbling.
				$sidebar.on('click touchend touchstart touchmove', function(event) {

					// >large? Bail.
						if (breakpoints.active('>large'))
							return;

					// Prevent propagation.
						event.stopPropagation();

				});

			// Hide panel on body click/tap.
				$body.on('click touchend', function(event) {

					// >large? Bail.
						if (breakpoints.active('>large'))
							return;

					// Deactivate.
setSidebar(false, false);

				});

		// Preserve desktop sidebar scroll position across page navigations.
		// Desktop stickiness is handled natively in CSS (position: sticky).
		$sidebar_inner.on('scroll', function() {
			if (breakpoints.active('>large') && navigationState)
				navigationState.setScroll(this.scrollTop);
		});
		$sidebar.on('click', 'a', function() {
			if (breakpoints.active('>large') && navigationState)
				navigationState.setScroll($sidebar_inner[0].scrollTop);
		});

	// Menu.
		var $menu = $('#menu'),
			$menu_openers = $menu.children('ul').find('.opener');

		// Openers.
			$menu_openers.each(function() {

				var $this = $(this);

				$this.on('click', function(event) {

					// Prevent default.
						event.preventDefault();

					// Toggle.
$menu_openers.not($this).removeClass('active').attr('aria-expanded', 'false').next('ul').prop('inert', true);
						$this.toggleClass('active');
$this.attr('aria-expanded', String($this.hasClass('active'))).next('ul').prop('inert', !$this.hasClass('active'));
if (breakpoints.active('>large') && navigationState) {
navigationState.set('pannen', $menu.find('[aria-controls="menu-pannen"]').hasClass('active'));
navigationState.set('keukenapparatuur', $menu.find('[aria-controls="menu-keukenapparatuur"]').hasClass('active'));
}

				});

			});

})(jQuery);