(function ($) {
    "use strict";

    // Initiate the wowjs animations
    if (typeof WOW !== "undefined") {
        new WOW().init();
    }


    // Sticky Navbar
    // On small screens the header must stay pinned: it holds the only menu
    // toggle, so hiding it on scroll-down would trap the visitor.
    var lastScrollTop = 0;

    function updateNavbar() {
        var $navbar = $('.sticky-top');
        if ($navbar.length === 0) {
            return;
        }

        var scrollTop = $(window).scrollTop();

        if (window.matchMedia("(max-width: 991.98px)").matches) {
            $navbar.addClass('shadow-sm').css('top', '0px');
        } else if (scrollTop > 200 && scrollTop > lastScrollTop) {
            $navbar.removeClass('shadow-sm').css('top', '-100px');
        } else {
            $navbar.addClass('shadow-sm').css('top', '0px');
        }

        lastScrollTop = scrollTop;
    }

    $(window).scroll(updateNavbar);
    $(window).resize(updateNavbar);
    updateNavbar();


    // Collapse the mobile menu after a link is followed, otherwise the panel
    // stays open over the page the visitor just navigated to.
    $('.navbar-collapse a[href]').on('click', function () {
        var $collapse = $('#navbarCollapse');
        if ($collapse.length === 0 || !$collapse.hasClass('show')) {
            return;
        }

        var href = $(this).attr('href');
        if (!href || href.charAt(0) === '#' || href.indexOf('.html') === -1) {
            return;
        }

        $collapse.removeClass('show');
        $('.navbar-toggler').attr('aria-expanded', 'false');
    });


    // Back to top button
    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            $('.back-to-top').fadeIn('slow');
        } else {
            $('.back-to-top').fadeOut('slow');
        }
    });
    $('.back-to-top').click(function () {
        $('html, body').animate({ scrollTop: 0 }, 1500, 'easeInOutExpo');
        return false;
    });


    // Statistics counters (optional, only where a counter exists)
    if ($('[data-toggle="counter-up"]').length > 0 && typeof counterUp !== "undefined") {
        $('[data-toggle="counter-up"]').counterUp({
            delay: 10,
            time: 2000
        });
    }


    // Portfolio filtering (optional, only used where portfolio markup exists)
    var $portfolio = $('.portfolio-container');
    if ($portfolio.length > 0 && typeof $.fn.isotope !== "undefined") {
        var portfolioIsotope = $portfolio.isotope({
            itemSelector: '.portfolio-item',
            layoutMode: 'fitRows'
        });
        $('#portfolio-flters li').on('click', function () {
            $('#portfolio-flters li').removeClass('active');
            $(this).addClass('active');
            portfolioIsotope.isotope({ filter: $(this).data('filter') });
        });
    }


    // Blog index: category filter and text search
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
                var nextUrl = filter === 'all' ? 'blog.html' : 'blog.html?category=' + encodeURIComponent(filter);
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


    // Pre-fill a contact form from the last saved Load Calculator summary (shared session)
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


// Cookie notice (kept outside jQuery so it works even if jQuery fails to load)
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
