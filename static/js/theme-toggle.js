// Dark Mode Toggle Functionality

// Initialize theme on page load
document.addEventListener('DOMContentLoaded', function() {
    // Add class to prevent transitions during initial load
    document.documentElement.classList.add('no-transitions');
    initializeTheme();
    setupToggleButton();
    // Remove the no-transitions class after theme is applied
    setTimeout(() => {
        document.documentElement.classList.remove('no-transitions');
    }, 100);
});

/**
 * Initialize theme based on localStorage or system preference
 */
function initializeTheme() {
    // Check if user has a saved preference
    const savedTheme = localStorage.getItem('theme');
    
    if (savedTheme) {
        // Use saved preference
        applyTheme(savedTheme);
    } else {
        // Check system preference
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        applyTheme(prefersDark ? 'dark' : 'light');
    }
}

/**
 * Apply theme to the document
 * @param {string} theme - 'light' or 'dark'
 */
function applyTheme(theme) {
    const htmlElement = document.documentElement;
    const body = document.body;
    const toggleBtn = document.getElementById('themeToggle');
    
    if (theme === 'dark') {
        body.classList.add('dark-mode');
        htmlElement.setAttribute('data-theme', 'dark');
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="fas fa-sun"></i>';
            toggleBtn.title = 'Switch to Light Mode';
        }
    } else {
        body.classList.remove('dark-mode');
        htmlElement.setAttribute('data-theme', 'light');
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="fas fa-moon"></i>';
            toggleBtn.title = 'Switch to Dark Mode';
        }
    }
    
    // Save preference to localStorage
    localStorage.setItem('theme', theme);
}

/**
 * Setup the toggle button click event
 */
function setupToggleButton() {
    const toggleBtn = document.getElementById('themeToggle');
    
    if (toggleBtn) {
        toggleBtn.addEventListener('click', toggleTheme);
    }
}

/**
 * Toggle between light and dark theme
 */
function toggleTheme() {
    const currentTheme = localStorage.getItem('theme') || 'light';
    const newTheme = currentTheme === 'light' ? 'dark' : 'light';
    
    // Disable transitions temporarily to prevent chart stuttering
    document.documentElement.classList.add('no-transitions');
    
    // Add animation effect
    const toggleBtn = document.getElementById('themeToggle');
    if (toggleBtn) {
        toggleBtn.style.transform = 'scale(0.95)';
        setTimeout(() => {
            toggleBtn.style.transform = 'scale(1)';
        }, 100);
    }
    
    applyTheme(newTheme);
    
    // Re-enable transitions after theme switch
    setTimeout(() => {
        document.documentElement.classList.remove('no-transitions');
    }, 100);
}

/**
 * Listen for system theme changes (if user changes system preference)
 */
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    // Only apply if user hasn't manually set a preference
    if (!localStorage.getItem('theme')) {
        applyTheme(e.matches ? 'dark' : 'light');
    }
});

// Keyboard shortcut: Ctrl/Cmd + Shift + D to toggle theme
document.addEventListener('keydown', function(event) {
    // Ctrl/Cmd + Shift + D
    if ((event.ctrlKey || event.metaKey) && event.shiftKey && event.key === 'D') {
        event.preventDefault();
        toggleTheme();
    }
});
