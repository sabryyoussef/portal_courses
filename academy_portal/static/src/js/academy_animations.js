/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

// Course Card Animations
publicWidget.registry.AcademyAnimations = publicWidget.Widget.extend({
    selector: '.academy-card',
    events: {
        'mouseenter': '_onMouseEnter',
        'mouseleave': '_onMouseLeave',
    },

    /**
     * @override
     */
    start: function () {
        this._super.apply(this, arguments);
        this._initAnimations();
    },

    /**
     * Initialize card animations
     * @private
     */
    _initAnimations: function () {
        this.$el.css({
            'transition': 'transform 0.3s ease, box-shadow 0.3s ease',
        });
    },

    /**
     * Handle mouse enter event
     * @private
     */
    _onMouseEnter: function () {
        this.$el.css({
            'transform': 'translateY(-10px)',
            'box-shadow': '0 12px 24px rgba(0,0,0,0.15)',
        });
    },

    /**
     * Handle mouse leave event
     * @private
     */
    _onMouseLeave: function () {
        this.$el.css({
            'transform': 'translateY(0)',
            'box-shadow': '0 2px 8px rgba(0,0,0,0.08)',
        });
    },
});

// Hero Carousel Auto-play Enhancement
publicWidget.registry.AcademyCarousel = publicWidget.Widget.extend({
    selector: '#heroCarousel',

    /**
     * @override
     */
    start: function () {
        this._super.apply(this, arguments);
        this._initCarousel();
        console.log("Academy Hero Carousel Initialized");
    },

    /**
     * Initialize carousel with auto-play
     * @private
     */
    _initCarousel: function () {
        // Ensure carousel auto-plays smoothly
        const carouselElement = this.$el[0];
        if (carouselElement && window.bootstrap) {
            const carousel = new window.bootstrap.Carousel(carouselElement, {
                interval: 4000,
                ride: 'carousel',
                pause: 'hover',
                wrap: true,
            });
        }
    },
});

// Partner Logo Hover Effects
publicWidget.registry.AcademyPartnerLogos = publicWidget.Widget.extend({
    selector: '.partner-logo',
    events: {
        'mouseenter': '_onLogoHover',
        'mouseleave': '_onLogoLeave',
    },

    /**
     * Handle logo hover
     * @private
     */
    _onLogoHover: function () {
        this.$el.css({
            'opacity': '1',
            'filter': 'grayscale(0%)',
            'transform': 'scale(1.1)',
        });
    },

    /**
     * Handle logo leave
     * @private
     */
    _onLogoLeave: function () {
        this.$el.css({
            'opacity': '0.6',
            'filter': 'grayscale(100%)',
            'transform': 'scale(1)',
        });
    },
});

// Smooth scroll for anchor links
publicWidget.registry.AcademySmoothScroll = publicWidget.Widget.extend({
    selector: 'a[href^="#"]',
    events: {
        'click': '_onSmoothScroll',
    },

    /**
     * Handle smooth scroll
     * @private
     * @param {Event} ev
     */
    _onSmoothScroll: function (ev) {
        const href = this.$el.attr('href');
        if (href !== '#' && href !== '#!') {
            const target = $(href);
            if (target.length) {
                ev.preventDefault();
                $('html, body').animate({
                    scrollTop: target.offset().top - 80
                }, 800);
            }
        }
    },
});

// Fade-in animation on scroll
publicWidget.registry.AcademyScrollAnimations = publicWidget.Widget.extend({
    selector: '.academy-latest-courses',

    /**
     * @override
     */
    start: function () {
        this._super.apply(this, arguments);
        this._initScrollAnimations();
    },

    /**
     * Initialize scroll-based animations
     * @private
     */
    _initScrollAnimations: function () {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    $(entry.target).find('.academy-card').each(function(index) {
                        setTimeout(() => {
                            $(this).css({
                                'opacity': '1',
                                'transform': 'translateY(0)',
                            });
                        }, index * 100);
                    });
                }
            });
        }, { threshold: 0.1 });

        if (this.$el[0]) {
            // Set initial state
            this.$el.find('.academy-card').css({
                'opacity': '0',
                'transform': 'translateY(20px)',
                'transition': 'opacity 0.6s ease, transform 0.6s ease',
            });
            
            observer.observe(this.$el[0]);
        }
    },
});

export default {
    AcademyAnimations: publicWidget.registry.AcademyAnimations,
    AcademyCarousel: publicWidget.registry.AcademyCarousel,
    AcademyPartnerLogos: publicWidget.registry.AcademyPartnerLogos,
    AcademySmoothScroll: publicWidget.registry.AcademySmoothScroll,
    AcademyScrollAnimations: publicWidget.registry.AcademyScrollAnimations,
};


