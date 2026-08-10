// Eco Tashkent — Auto theme, glass navbar, utilities
(function () {
    const STORAGE_KEY = 'eco-theme';
    const mq = window.matchMedia('(prefers-color-scheme: dark)');

    function resolveTheme() {
        const saved = localStorage.getItem(STORAGE_KEY);
        if (saved === 'light' || saved === 'dark') return saved;
        return mq.matches ? 'dark' : 'light';
    }

    function updateToggleIcon(theme) {
        const toggle = document.getElementById('theme-toggle');
        if (!toggle) return;
        const icon = toggle.querySelector('i');
        if (icon) {
            icon.className = theme === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-stars-fill';
        }
        const isAuto = !localStorage.getItem(STORAGE_KEY);
        toggle.title = isAuto ? 'Tizim rejimi (bosib o\'zgartiring)' : (theme === 'dark' ? 'Light mode' : 'Dark mode');
    }

    function applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        document.documentElement.style.colorScheme = theme;
        updateToggleIcon(theme);
    }

    applyTheme(resolveTheme());

    mq.addEventListener('change', function (e) {
        if (!localStorage.getItem(STORAGE_KEY)) {
            applyTheme(e.matches ? 'dark' : 'light');
        }
    });

    document.addEventListener('DOMContentLoaded', function () {
        const toggle = document.getElementById('theme-toggle');
        if (toggle) {
            toggle.addEventListener('click', function () {
                const current = document.documentElement.getAttribute('data-theme');
                const next = current === 'dark' ? 'light' : 'dark';
                localStorage.setItem(STORAGE_KEY, next);
                applyTheme(next);
            });

            toggle.addEventListener('dblclick', function () {
                localStorage.removeItem(STORAGE_KEY);
                applyTheme(resolveTheme());
            });
        }

        const navbar = document.querySelector('.eco-navbar');
        if (navbar) {
            window.addEventListener('scroll', function () {
                navbar.classList.toggle('scrolled', window.scrollY > 20);
            }, { passive: true });
        }

        const path = window.location.pathname;
        document.querySelectorAll('.eco-nav-link, .mobile-nav a').forEach(function (link) {
            const href = link.getAttribute('href');
            if (href && path.startsWith(href) && href !== '/') {
                link.classList.add('active');
            } else if (href === '/' && path === '/') {
                link.classList.add('active');
            }
        });
    });
})();
