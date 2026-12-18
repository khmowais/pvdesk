(function ($) {
    "use strict";

    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");


    // Sticky header: compact on scroll, hide on scroll-down on wide screens only.
    var lastScrollTop = 0;
    var navTicking = false;

    function updateNavbar() {
        var $navbar = $('.sticky-top');
        if ($navbar.length === 0) {
            return;
        }

        var scrollTop = $(window).scrollTop();
        $navbar.toggleClass('is-scrolled', scrollTop > 8);

        if (window.matchMedia("(min-width: 1200px)").matches) {
            if (scrollTop > 240 && scrollTop > lastScrollTop) {
                $navbar.addClass('nav-hidden');
            } else {
                $navbar.removeClass('nav-hidden');
            }
        } else {
            $navbar.removeClass('nav-hidden');
        }

        lastScrollTop = scrollTop;
        navTicking = false;
    }

    function requestNavUpdate() {
        if (!navTicking) {
            window.requestAnimationFrame(updateNavbar);
            navTicking = true;
        }
    }

    $(window).on('scroll', requestNavUpdate);
    $(window).on('resize', requestNavUpdate);
    updateNavbar();


    // Collapse the mobile menu after a link is followed.
    $('.navbar-collapse a[href]').on('click', function () {
        var $collapse = $('#navbarCollapse');
        if ($collapse.length === 0 || !$collapse.hasClass('show')) {
            return;
        }

        var href = $(this).attr('href');
        if (!href || href.charAt(0) === '#' || $(this).hasClass('dropdown-toggle') || $(this).attr('target') === '_blank') {
            return;
        }

        $collapse.removeClass('show');
        $('.navbar-toggler').attr('aria-expanded', 'false');
    });


    // Back to top
    var $backToTop = $('.back-to-top');
    if ($backToTop.length > 0) {
        $(window).on('scroll', function () {
            if ($(window).scrollTop() > 420) {
                $backToTop.addClass('is-visible');
            } else {
                $backToTop.removeClass('is-visible');
            }
        });
        $backToTop.on('click', function (event) {
            event.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: reduceMotion.matches ? 'auto' : 'smooth'
            });
        });
    }


    // Interactive sizing desk tabs
    var desk = document.querySelector('[data-desk]');
    if (desk) {
        var deskTabs = Array.prototype.slice.call(desk.querySelectorAll('.desk-tab'));
        var deskPanels = Array.prototype.slice.call(desk.querySelectorAll('.desk-panel'));
        var activateDesk = function (index, moveFocus) {
            deskTabs.forEach(function (tab, i) {
                var active = i === index;
                tab.classList.toggle('is-active', active);
                tab.setAttribute('aria-selected', active ? 'true' : 'false');
                tab.tabIndex = active ? 0 : -1;
                if (deskPanels[i]) {
                    deskPanels[i].classList.toggle('is-active', active);
                    deskPanels[i].hidden = !active;
                }
            });
            if (moveFocus) {
                deskTabs[index].focus();
            }
        };

        deskTabs.forEach(function (tab, i) {
            tab.addEventListener('click', function () {
                activateDesk(i, false);
            });
            tab.addEventListener('keydown', function (event) {
                var next = null;
                if (event.key === 'ArrowRight') {
                    next = (i + 1) % deskTabs.length;
                } else if (event.key === 'ArrowLeft') {
                    next = (i - 1 + deskTabs.length) % deskTabs.length;
                } else if (event.key === 'Home') {
                    next = 0;
                } else if (event.key === 'End') {
                    next = deskTabs.length - 1;
                }
                if (next !== null) {
                    event.preventDefault();
                    activateDesk(next, true);
                }
            });
        });
    }


    // Hero interactive roof-plan example
    var heroSizer = document.querySelector('.hero-sizer');
    if (heroSizer) {
        var energyInput = document.getElementById('hero-energy');
        var pshInput = document.getElementById('hero-psh');
        if (energyInput && pshInput) {
            var heroSlots = Array.prototype.slice.call(heroSizer.querySelectorAll('.sch-slot'));
            var setTrackFill = function (input) {
                var min = parseFloat(input.min);
                var max = parseFloat(input.max);
                var value = parseFloat(input.value);
                var pct = ((value - min) / (max - min)) * 100;
                input.style.setProperty('--pct', pct.toFixed(1) + '%');
            };
            var updateHeroSizer = function () {
                var energy = parseFloat(energyInput.value);
                var psh = parseFloat(pshInput.value);
                var performanceRatio = 0.78;
                var moduleKw = 0.55;
                var moduleArea = 2.62;
                var count = Math.min(
                    heroSlots.length,
                    Math.ceil((energy / (psh * performanceRatio)) / moduleKw)
                );
                var installed = count * moduleKw;
                var area = count * moduleArea;
                var output = installed * psh * performanceRatio;

                for (var i = 0; i < heroSlots.length; i++) {
                    heroSlots[i].classList.toggle('is-on', i < count);
                }

                document.getElementById('hero-energy-out').textContent = energy.toFixed(0);
                document.getElementById('hero-psh-out').textContent = psh.toFixed(1);
                document.getElementById('hero-out-kwp').textContent = installed.toFixed(2) + ' kWp';
                document.getElementById('hero-out-modules').textContent = count + ' × 550 W';
                document.getElementById('hero-out-area').textContent = area.toFixed(1) + ' M² ARRAY AREA';
                document.getElementById('hero-out-output').textContent = output.toFixed(1) + ' kWh/day';
                document.getElementById('hero-out-assump').textContent =
                    energy.toFixed(0) + ' kWh/day · ' + psh.toFixed(1) + ' PSH · 78% PR';

                var status = document.getElementById('hero-sizer-status');
                if (status) {
                    status.textContent = count + ' modules, ' + installed.toFixed(2) +
                        ' kilowatts peak, about ' + output.toFixed(1) + ' kilowatt hours per day.';
                }

                setTrackFill(energyInput);
                setTrackFill(pshInput);
            };

            energyInput.addEventListener('input', updateHeroSizer);
            pshInput.addEventListener('input', updateHeroSizer);
            updateHeroSizer();
        }
    }


    // Reading progress bar on long-form article pages.
    var article = document.querySelector('.article-body');
    if (article) {
        var progress = document.createElement('div');
        progress.className = 'reading-progress';
        progress.setAttribute('aria-hidden', 'true');
        var progressBar = document.createElement('span');
        progress.appendChild(progressBar);
        document.body.appendChild(progress);

        var progressTicking = false;
        var updateProgress = function () {
            var rect = article.getBoundingClientRect();
            var viewport = window.innerHeight || document.documentElement.clientHeight;
            var total = rect.height - viewport;
            var ratio = total > 0 ? Math.min(1, Math.max(0, (-rect.top) / total)) : 0;
            progressBar.style.transform = 'scaleX(' + ratio.toFixed(4) + ')';
            progressTicking = false;
        };
        $(window).on('scroll', function () {
            if (!progressTicking) {
                window.requestAnimationFrame(updateProgress);
                progressTicking = true;
            }
        });
        $(window).on('resize', updateProgress);
        updateProgress();
    }


    // Blog index: category filter and live text search.
    var $blogGrid = $('#blog-grid');
    if ($blogGrid.length > 0) {
        var $blogItems = $blogGrid.find('.blog-item');
        var $blogFilters = $('.blog-filter-btn');
        var $blogSearch = $('#blog-search-input');
        var $blogCount = $('#blog-result-count');
        var $blogEmpty = $('#blog-empty');
        var activeBlogFilter = 'all';

        var applyBlogFilter = function () {
            var query = String($blogSearch.val() || '').trim().toLowerCase();
            var shown = 0;
            $blogItems.each(function () {
                var $item = $(this);
                var categoryMatch = activeBlogFilter === 'all' ||
                    String($item.data('category')) === activeBlogFilter;
                var queryMatch = !query ||
                    String($item.data('search') || '').indexOf(query) !== -1;
                var visible = categoryMatch && queryMatch;
                $item.prop('hidden', !visible);
                if (visible) {
                    shown += 1;
                }
            });
            $blogCount.text('Showing ' + shown + ' of ' + $blogItems.length + ' articles');
            $blogEmpty.prop('hidden', shown !== 0);
        };

        var setBlogFilter = function (filter, updateUrl) {
            activeBlogFilter = filter;
            $blogFilters.each(function () {
                var $btn = $(this);
                var isActive = String($btn.data('filter')) === filter;
                $btn.toggleClass('active', isActive).attr('aria-pressed', isActive ? 'true' : 'false');
            });
            if (updateUrl && window.history && window.history.replaceState) {
                var nextUrl = filter === 'all' ? '/blogs/' : '/blogs/?category=' + encodeURIComponent(filter);
                window.history.replaceState(null, '', nextUrl);
            }
            applyBlogFilter();
        };

        $blogFilters.on('click', function () {
            setBlogFilter(String($(this).data('filter')), true);
        });
        $blogSearch.on('input', applyBlogFilter);

        var initialFilter = new URLSearchParams(window.location.search).get('category');
        var hasInitialFilter = initialFilter &&
            $blogFilters.filter(function () { return String($(this).data('filter')) === initialFilter; }).length > 0;
        setBlogFilter(hasInitialFilter ? initialFilter : 'all', false);
    }


    // Pre-fill a contact form from the last saved Load Calculator summary (same browser session).
    var storedSummary = null;
    try {
        storedSummary = window.sessionStorage.getItem('pvdeskLoadSummary');
    } catch (error) {
        storedSummary = null;
    }

    if (storedSummary) {
        var $prefillBox = $('#calculator-prefill');
        if ($prefillBox.length > 0) {
            $prefillBox.val(storedSummary);
            $('#calculator-prefill-wrap').show();
        }
    }

})(jQuery);


// Cookie notice (outside jQuery so it still works if jQuery fails to load).
(function () {
    "use strict";

    var STORAGE_KEY = "pvdeskCookieConsent";

    function readConsent() {
        try {
            return window.localStorage.getItem(STORAGE_KEY);
        } catch (error) {
            return null;
        }
    }

    function storeConsent(value) {
        try {
            window.localStorage.setItem(STORAGE_KEY, value);
        } catch (error) {
            // Storage may be blocked; the banner still dismisses for this page view.
        }
    }

    document.addEventListener("DOMContentLoaded", function () {
        var banner = document.getElementById("cookie-banner");
        if (!banner || readConsent()) {
            return;
        }

        banner.classList.add("show");

        var accept = document.getElementById("cookie-accept");
        if (accept) {
            accept.addEventListener("click", function () {
                storeConsent("accepted");
                banner.classList.remove("show");
            });
        }
    });
})();
