window.addEventListener('DOMContentLoaded', function () {
    const loader = document.getElementById('page-loader');
    if (loader) {
        window.requestAnimationFrame(() => {
            setTimeout(() => loader.classList.add('hidden'), 250);
        });
    }

    const header = document.querySelector('.site-header');
    const toggle = document.querySelector('.nav-toggle');
    if (toggle && header) {
        toggle.addEventListener('click', function () {
            const expanded = this.getAttribute('aria-expanded') === 'true';
            this.setAttribute('aria-expanded', String(!expanded));
            header.classList.toggle('nav-open');
        });
    }
});
