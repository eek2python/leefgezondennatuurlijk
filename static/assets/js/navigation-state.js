/* Read before the stylesheet so desktop navigation has the right first paint. */
(function() {
	'use strict';
	var root = document.documentElement;
	var keys = {
		sidebar: 'lng.navigation.desktop.sidebar',
		pannen: 'lng.navigation.desktop.pannen',
		keukenapparatuur: 'lng.navigation.desktop.keukenapparatuur'
	};
	var scrollKey = 'lng.navigation.desktop.sidebarScroll';
	var values = { sidebar: true, pannen: false, keukenapparatuur: false };

	Object.keys(keys).forEach(function(name) {
		try {
			var saved = localStorage.getItem(keys[name]);
			if (saved === 'true' || saved === 'false')
				values[name] = saved === 'true';
		} catch (error) {
			// Storage can be disabled; the current page must remain usable.
		}
		root.setAttribute('data-nav-' + name, String(values[name]));
	});

	window.navigationState = {
		get: function(name) { return values[name]; },
		set: function(name, open) {
			values[name] = open;
			root.setAttribute('data-nav-' + name, String(open));
			try {
				localStorage.setItem(keys[name], String(open));
			} catch (error) {
				// Keep the in-page state even if persistence is unavailable.
			}
		},
		getScroll: function() {
			try {
				var value = Number(sessionStorage.getItem(scrollKey));
				return isFinite(value) && value > 0 ? value : 0;
			} catch (error) {
				return 0;
			}
		},
		setScroll: function(top) {
			try {
				sessionStorage.setItem(scrollKey, String(Math.max(0, Math.round(top || 0))));
			} catch (error) {
				// Ignore storage errors.
			}
		}
	};
})();
