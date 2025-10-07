document.addEventListener('DOMContentLoaded', () => {
    const themeToggleBtn = document.getElementById('theme-toggle');
    const body = document.body;

    const applySavedTheme = () => {
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'light') {
            body.classList.add('light-theme');
        }
    };

    const handleThemeToggle = () => {
        body.classList.toggle('light-theme');

        if (body.classList.contains('light-theme')) {
            localStorage.setItem('theme', 'light');
        } else {
            localStorage.setItem('theme', 'dark');
        }
    };

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', handleThemeToggle);
    }
    
    applySavedTheme();

    const updateAuthButton = () => {
        const authButton = document.getElementById('authButton');
        const user = JSON.parse(localStorage.getItem('user'));
        
        if (authButton && user) {
            authButton.textContent = user.name;
            authButton.href = '#';
            authButton.addEventListener('click', (e) => {
                e.preventDefault();
                if (confirm('Do you want to logout?')) {
                    fetch('/api/logout', { method: 'POST' })
                        .then(() => {
                            localStorage.removeItem('user');
                            window.location.href = '/';
                        });
                }
            });
        }
    };

    updateAuthButton();

    const navLinksList = document.querySelectorAll('.nav-link');
    navLinksList.forEach(link => {
        link.addEventListener('click', (event) => {
            // Only prevent default for links that don't have a real href
            if (link.getAttribute('href') === '#') {
                event.preventDefault();
            }
            // Update active class
            document.querySelector('.nav-link.active')?.classList.remove('active');
            event.currentTarget.classList.add('active');
        });
    });

    const header = document.querySelector('.main-header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 10) {
            header.style.boxShadow = "0 8px 32px rgba(0, 0, 0, 0.12)";
        } else {
            header.style.boxShadow = "none";
        }
    });

    // Hamburger menu: toggle mobile dropdown (.nav-links)
    const hamburger = document.getElementById('hamburger');
    const navLinksContainer = document.querySelector('.nav-links');
    if (hamburger && navLinksContainer) {
        // Ensure ARIA default state
        hamburger.setAttribute('aria-expanded', 'false');

        hamburger.addEventListener('click', (e) => {
            e.preventDefault();
            const isOpen = navLinksContainer.classList.toggle('open');
            hamburger.setAttribute('aria-expanded', String(isOpen));
        });

        // Close menu when a nav link is clicked (useful on mobile)
        navLinksContainer.querySelectorAll('a.nav-link').forEach((a) => {
            a.addEventListener('click', () => {
                if (navLinksContainer.classList.contains('open')) {
                    navLinksContainer.classList.remove('open');
                    hamburger.setAttribute('aria-expanded', 'false');
                }
            });
        });

        // Optional: close when clicking outside the menu on small screens
        document.addEventListener('click', (event) => {
            const target = event.target;
            if (!navLinksContainer.contains(target) && !hamburger.contains(target)) {
                if (navLinksContainer.classList.contains('open')) {
                    navLinksContainer.classList.remove('open');
                    hamburger.setAttribute('aria-expanded', 'false');
                }
            }
        });
    }
});
