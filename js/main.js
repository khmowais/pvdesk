(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner();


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
